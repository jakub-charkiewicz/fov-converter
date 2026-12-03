// Convert field of view (FOV) between games and screen shapes (Hor+ scaling).
// Web version: https://gcscheats.com/tools/fov-converter/
// Presets mirror fov-presets.json. No dependencies.

const PRESETS = Object.fromEntries([
  {"id": "cs2", "axis": "horizontal", "reference_aspect": "4:3", "min": 90, "max": 90},
  {"id": "apex", "axis": "horizontal", "reference_aspect": "4:3", "min": 70, "max": 110, "slider_scale": 0.9625, "slider_scale_origin": 70},
  {"id": "cod", "axis": "horizontal", "reference_aspect": "16:9", "min": 60, "max": 120},
  {"id": "overwatch", "axis": "horizontal", "reference_aspect": "16:9", "min": 80, "max": 103},
  {"id": "pubg", "axis": "horizontal", "reference_aspect": "16:9", "min": 80, "max": 103},
  {"id": "r6", "axis": "vertical", "reference_aspect": null, "min": 60, "max": 90},
  {"id": "bf6", "axis": "horizontal", "reference_aspect": "16:9", "min": 85, "max": 120},
  {"id": "battlefield", "axis": "vertical", "reference_aspect": null},
  {"id": "rust", "axis": "vertical", "reference_aspect": null, "min": 70, "max": 90},
  {"id": "tarkov", "axis": "vertical", "reference_aspect": null, "min": 50, "max": 75},
  {"id": "minecraft", "axis": "vertical", "reference_aspect": null, "min": 30, "max": 110},
  {"id": "finals", "axis": "vertical", "reference_aspect": null, "min": 45, "max": 100},
  {"id": "hunt", "axis": "horizontal", "reference_aspect": "16:9", "min": 85, "max": 110},
  {"id": "grayzone", "axis": "vertical", "reference_aspect": null, "min": 50, "max": 75},
  {"id": "hscreen", "axis": "horizontal", "reference_aspect": "screen"},
  {"id": "h169", "axis": "horizontal", "reference_aspect": "16:9"},
  {"id": "h43", "axis": "horizontal", "reference_aspect": "4:3"},
  {"id": "vert", "axis": "vertical", "reference_aspect": null}
].map((p) => [p.id, p]));

const RAD = Math.PI / 180;
const aspect = (r) => { const [w, h] = String(r).split(":").map(Number); return w / h; };
const hToV = (h, ar) => 2 * Math.atan(Math.tan((h * RAD) / 2) / ar) / RAD;
const vToH = (v, ar) => 2 * Math.atan(Math.tan((v * RAD) / 2) * ar) / RAD;
const refAspect = (p, screen) => aspect(p.reference_aspect === "screen" ? screen : p.reference_aspect);
const round1 = (x) => Math.round(x * 10) / 10;

function toVertical(value, preset, screen = "16:9") {
  const p = PRESETS[preset];
  let deg = value;
  if (p.slider_scale) deg = p.slider_scale_origin + (value - p.slider_scale_origin) * p.slider_scale;
  return p.axis === "vertical" ? deg : hToV(deg, refAspect(p, screen));
}

function fromVertical(v, preset, screen = "16:9") {
  const p = PRESETS[preset];
  let deg = p.axis === "vertical" ? v : vToH(v, refAspect(p, screen));
  if (p.slider_scale) deg = p.slider_scale_origin + (deg - p.slider_scale_origin) / p.slider_scale;
  return deg;
}

function convert(value, from, to, fromScreen = "16:9", toScreen = "16:9") {
  const v = toVertical(value, from, fromScreen);
  const result = round1(fromVertical(v, to, toScreen));
  const t = PRESETS[to];
  const out = { value: result, vertical: round1(v), horizontal_on_screen: round1(vToH(v, aspect(toScreen))), in_range: true };
  if (t.min !== undefined && (result < t.min || result > t.max)) {
    out.in_range = false;
    out.closest_allowed = Math.min(Math.max(result, t.min), t.max);
  }
  return out;
}

if (typeof module !== "undefined") module.exports = { PRESETS, convert, toVertical, fromVertical };
