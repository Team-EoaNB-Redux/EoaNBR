---
name: hoi4-law-icons
description: Draw and revise EoaNBR HOI4 law icons in the existing embossed bronze style. Use for one law, a group of internal politics laws, or reviewing and exporting transparent PNG and DDS icons.
---

# EoaNBR law icons

Design the symbols yourself with Python drawing primitives. The shared renderer supplies the material, highlights, bevels, shadows and transparency. It needs no image service or API key. The eight [diplomacy drawings](designs/diplomacy.py) are complete examples.

## Find the laws and references

Work from the repository root. Commands below use `python` for the active project interpreter. If the dependencies are missing, use a virtual environment outside `toi/` with Python 3.11 or newer. For example, create one with `python -m venv .venv` and use `.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on macOS/Linux in place of `python`.

```sh
python -m pip install -r .agents/skills/hoi4-law-icons/scripts/requirements.txt
python .agents/skills/hoi4-law-icons/scripts/laws.py groups
python .agents/skills/hoi4-law-icons/scripts/laws.py show army_model
python .agents/skills/hoi4-law-icons/scripts/laws.py refs
```

- Replace `army_model` with the requested group. `show` reads the law IDs, current pictures and English descriptions from the checkout. `groups` counts files by law ID. Check aliases before calling an icon missing. For example, Census Voting has artwork called `census_suffrage.dds`. Several legislature laws share the same placeholder picture.
- Inspect `output/law-icons/references.png` or a relevant crop. Use the existing law artwork for scale, silhouettes and palette. To reproduce the original eight designs run `python .agents/skills/hoi4-law-icons/scripts/laws.py render diplomacy`.
- For each requested law, choose a recognizable object or pair of objects that conveys its description. Compare neighboring laws as a set. Give them different silhouettes at 64 px. Prefer period objects, clear gaps and restrained detail. Keep the background transparent and lettering off the artwork.

## Draw and iterate

```sh
python .agents/skills/hoi4-law-icons/scripts/laws.py new army_model
# Draw the laws in the printed Python file before rendering.
python .agents/skills/hoi4-law-icons/scripts/laws.py render army_model
```

`new` creates [designs](designs)/GROUP.py with a function per law. Replace the exceptions with actual drawings. Edit existing designs in place when revising them. For an exploratory file, pass the same `--design output/law-icons/draft.py` to both commands. Design files run as Python, so review unfamiliar code before executing it. For a subset, append e.g. `--only feudal_levies professional_army` to `show`, `new` and `render`. Keep reusable drawings with their group when sharing them.

For example, this Term Elections design places a check mark on a calendar.

```python
from bronze import P, line

def law_term_elections():
    P([19, 28, 109, 28, 109, 109, 19, 109], 129, b=2)
    P([24, 47, 104, 47, 104, 104, 24, 104], 183)
    for x in (39, 89):
        line(f"M {x} 17 L {x} 36", 10, 179, b=2, bulge=18)
    line("M 40 74 L 56 90 L 88 58", 11, 95, b=1.5)
```

- Reuse the shared objects in [motifs.py](scripts/motifs.py) (coins, buildings, people, ships, tools, `prohibit`, `shield`) before drawing new ones. Place them with `at(motif, x, y, scale, rotation, *args, flip=False)`. `@frame(scale, cx, cy)` resizes and recentres a finished design. The groups in [designs](designs) show how they combine.
- Each function starts on a fresh 128×128 transparent canvas. Coordinates run right and down from the top left. Paint back to front. Aim for about 6–12 px of clear margin along the long dimension. The renderer draws at 5× internally.
- `P(path, t=156, b=1.1, edge=.55)` paints a raised face and returns its mask. Use a flat polygon list, `oval(x,y,rx,ry)`, `star(x,y,r)` or absolute path commands `M L Q C Z`. Use `t` about 90–125 for recesses, 140–180 for bronze and 190–215 for highlights. `b` controls bevel width. Try `bulge=15` for roundness.
- `line(path,width,t)` strokes a path. `mark(path,t,clip=face)` paints a fine flat facet or engraving. `bead(x,y,r)` adds a stud. For broad surfaces use `shade=lambda x,y: ...` to add light in local coordinates with NumPy. See the flag in `law_jingoism`.
- `with place(x,y,rot,sx,sy,ox,oy):` maps local point (ox,oy) to (x,y) after scaling and clockwise rotation in degrees. Use `sx=-1, sy=1` for a horizontal reflection. See `law_ultramilitarism` for paired objects.

## Verify and deliver

Open the generated `output/law-icons/GROUP/preview.png` and compare both sizes with the references. Check for merged edges, clipping, illegible details and inconsistent weight. Adjust shapes and render again. Use `--replace` for your own review files or `--out DIRECTORY` for separate variants. A partial render shows only the selected laws on the sheet. Render the full requested set for delivery.

The exporter verifies alpha margins, the 128×128 uncompressed DDS layout against `chiefdom.dds`, and decoded pixel equality with PNG. Share the sheet and the output location. Distinguish this review from in-game testing.

Keep exploration outside `toi/`. For requested integration follow the repository's approval rule for new mod files and its `hoi4-gui` workflow for sprite edits. Check `picture` in `toi/common/ideas/_internal_politics_tokens.txt` and the corresponding `GFX_idea_law_*` entry in `toi/interface/eoanbr/mechanics/political/internal_politics.gfx` before assigning a texture. Avoid replacing art shared by unrelated laws.
