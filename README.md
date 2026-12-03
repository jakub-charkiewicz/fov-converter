# FOV Converter

Carry your field of view between games and screen shapes. Games don't agree on how to measure FOV: CS2 and Apex measure it horizontally against a 4:3 frame, Call of Duty and Overwatch 2 horizontally against 16:9, and Rainbow Six Siege, Rust and Escape from Tarkov vertically. The same number can show a very different view. This library turns any setting into the true vertical angle and back, so both games show the world at the same size.

Python and JavaScript, no dependencies. Game presets live in [`fov-presets.json`](fov-presets.json).

Prefer a web page? The free version with a live result and range warnings: **https://gcscheats.com/tools/fov-converter/**

## Examples

| From | To | Result |
|---|---|---|
| CS2 90 (locked) | Call of Duty / Warzone | **106.3** |
| Overwatch 2 103 | Apex Legends | **87.3** |
| Apex Legends 110 | Horizontal FOV at 4:3 | **108.5** (Apex's slider is compressed) |
| Call of Duty 120 | Overwatch 2 | 120, outside OW2's 80 to 103 range, closest is **103** |

```bash
python fov.py 90 cs2 cod          # cs2 90 -> cod 106.3
python fov.py 90 cs2 cod 21:9     # same view; 120.5 degrees across an ultrawide
```

```python
from fov import convert
convert(90, "cs2", "overwatch")
# {'value': 106.3, 'vertical': 73.7, 'horizontal_on_screen': 106.3, 'in_range': False, 'closest_allowed': 103.0}
```

```js
const { convert } = require("./fov.js");
convert(70, "r6", "rust").value; // 70 (both are vertical)
```

## Presets

| id | Game or measure | Axis | Reference | Range |
|---|---|---|---|---|
| `cs2` | Counter-Strike 2 / CS:GO | horizontal | 4:3 | locked at 90 |
| `apex` | Apex Legends | horizontal | 4:3 | 70 to 110 (slider scaled 0.9625 from 70) |
| `cod` | Call of Duty / Warzone | horizontal | 16:9 | 60 to 120 |
| `overwatch` | Overwatch 2 | horizontal | 16:9 | 80 to 103 |
| `pubg` | PUBG (first person) | horizontal | 16:9 | 80 to 103 |
| `r6` | Rainbow Six Siege | vertical | | 60 to 90 |
| `bf6` | Battlefield 6 | horizontal | 16:9 | 85 to 120 |
| `battlefield` | Battlefield 2042 / V / 1 | vertical | | |
| `rust` | Rust | vertical | | 70 to 90 |
| `tarkov` | Escape from Tarkov | vertical | | 50 to 75 |
| `minecraft` | Minecraft (Java) | vertical | | 30 to 110 |
| `finals` | The Finals | vertical | | 45 to 100 |
| `hunt` | Hunt: Showdown 1896 | horizontal | 16:9 | 85 to 110 |
| `grayzone` | Gray Zone Warfare | vertical | | 50 to 75 |
| `hscreen` | Horizontal FOV on your own screen | horizontal | your screen | |
| `h169` / `h43` | Horizontal FOV at 16:9 / 4:3 | horizontal | 16:9 / 4:3 | |
| `vert` | Vertical FOV | vertical | | |

Battlefield 6 is the odd one out in its series: its slider is horizontal at 16:9, so a Battlefield 2042 value does not carry over unconverted.

## The maths

With Hor+ scaling the vertical angle stays fixed and wider screens see more at the sides:

```
vertical   = 2 * atan( tan(horizontal / 2) / aspect )
horizontal = 2 * atan( tan(vertical / 2)   * aspect )
```

A horizontal setting is first converted at its own reference aspect (4:3 for CS2, 16:9 for Call of Duty), then the vertical angle is converted into the target's measure. Apex's slider is mapped with `degrees = 70 + (slider - 70) * 0.9625` before that.

Matching FOV goes hand in hand with matching sensitivity: see [game-sensitivity-conversion](https://github.com/jakub-charkiewicz/game-sensitivity-conversion) or the [sensitivity converter](https://gcscheats.com/tools/sensitivity-converter/).

## Tests

```bash
python -m unittest test_fov
```

## Licence

Code under MIT, preset data under CC BY 4.0. Presets from the [GCS Cheats FOV converter](https://gcscheats.com/tools/fov-converter/); please credit it with a link if you reuse them.
