"""Convert field of view (FOV) between games and screen shapes.

Every game measures FOV its own way: horizontally against 4:3 (CS2, Apex),
horizontally against 16:9 (Call of Duty, Overwatch 2) or vertically (Rainbow Six
Siege, Rust, Tarkov). This turns any value into the true vertical angle and back,
using Hor+ scaling. Game data is in fov-presets.json.

Web version: https://gcscheats.com/tools/fov-converter/
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRESETS = {p["id"]: p for p in json.load(open(os.path.join(HERE, "fov-presets.json")))["presets"]}


def aspect(ratio):
    """'16:9' -> 1.777..."""
    w, h = (float(x) for x in str(ratio).split(":"))
    return w / h


def h_to_v(h_deg, ar):
    return math.degrees(2 * math.atan(math.tan(math.radians(h_deg) / 2) / ar))


def v_to_h(v_deg, ar):
    return math.degrees(2 * math.atan(math.tan(math.radians(v_deg) / 2) * ar))


def _ref_aspect(p, screen):
    return aspect(screen if p["reference_aspect"] == "screen" else p["reference_aspect"])


def to_vertical(value, preset, screen="16:9"):
    """True vertical FOV in degrees for a setting in the given preset."""
    p = PRESETS[preset]
    deg = value
    if p.get("slider_scale"):
        o = p["slider_scale_origin"]
        deg = o + (value - o) * p["slider_scale"]
    if p["axis"] == "vertical":
        return deg
    return h_to_v(deg, _ref_aspect(p, screen))


def from_vertical(v_deg, preset, screen="16:9"):
    """Setting to type into the given preset for a true vertical FOV."""
    p = PRESETS[preset]
    deg = v_deg if p["axis"] == "vertical" else v_to_h(v_deg, _ref_aspect(p, screen))
    if p.get("slider_scale"):
        o = p["slider_scale_origin"]
        deg = o + (deg - o) / p["slider_scale"]
    return deg


def convert(value, from_preset, to_preset, from_screen="16:9", to_screen="16:9"):
    """Return a dict: the target setting, its allowed range check and the real angles."""
    v = to_vertical(value, from_preset, from_screen)
    result = from_vertical(v, to_preset, to_screen)
    t = PRESETS[to_preset]
    out = {
        "value": round(result, 1),
        "vertical": round(v, 1),
        "horizontal_on_screen": round(v_to_h(v, aspect(to_screen)), 1),
        "in_range": True,
    }
    if "min" in t and not t["min"] <= round(result, 1) <= t["max"]:
        out["in_range"] = False
        out["closest_allowed"] = min(max(round(result, 1), t["min"]), t["max"])
    return out


if __name__ == "__main__":
    if len(sys.argv) not in (4, 5):
        print("usage: python fov.py <fov> <from> <to> [screen e.g. 21:9]")
        print("presets:", ", ".join(PRESETS))
        sys.exit(1)
    screen = sys.argv[4] if len(sys.argv) == 5 else "16:9"
    r = convert(float(sys.argv[1]), sys.argv[2], sys.argv[3], screen, screen)
    print("%s %s -> %s %s" % (sys.argv[2], sys.argv[1], sys.argv[3], r["value"]))
    print("vertical %.1f, horizontal on a %s screen %.1f" % (r["vertical"], screen, r["horizontal_on_screen"]))
    if not r["in_range"]:
        print("outside the target's range; closest setting:", r["closest_allowed"])
