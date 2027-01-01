---
name: hoi4-gui
description: >-
  Author, debug, lint, and pixel-accurately preview Hearts of Iron IV (.gui / .gfx /
  scripted_gui) interfaces. Use whenever editing or designing HOI4 UI screens (especially
  in EoaNBR's economy window, state view, popups, graphs, or tab layouts) so layouts
  follow Clausewitz GUI quirks and are verified visually with real BMFont + 9-slice renders
  before testing in-game.
---

# HOI4 GUI Engineering & Pixel-Accurate Preview Skill

Use this skill for any work touching `interface/*.gui`, `interface/*.gfx`, `common/scripted_guis/*.txt`, or UI localisation in HOI4 (and specifically EoaNBR).

## 1. Clausewitz GUI Quirks (Why Blind Edits Fail)

1. **`corneredTileSpriteType` vs plain `spriteType` on `background`**
   - A `corneredTileSpriteType` 9-slices to fill its container's `size` using `borderSize` from `.gfx`. Keep container dimensions `>= 2 * borderSize` (except intentionally collapsed divider strips).
   - A plain `spriteType` used as `background` **ignores `containerWindowType`'s `size` and draws at native texture pixels**. Never assume a `spriteType` stretches (e.g. `GFX_economy_graph_background` is fixed at `414×114`).
2. **Always inspect `.dds` pixels before placing art**
   - Tile sprites often contain transparent outer margins, ornate corner flourishes, baked-in title bars (`GFX_tiled_header_gold_trim_2`), or offset divider lines (`GFX_tiled_header_gold_line_horizontal` draws ONLY 5 px above its bottom edge; `GFX_tiled_header_gold_line_vertical` draws ONLY 5 px left of its right edge).
   - See [references/eoanbr_sprites.md](references/eoanbr_sprites.md) for measured EoaNBR sprite geometry, or measure new `.dds` textures with PIL before positioning widgets.
3. **Responsive sizing (`%`, `%%`, negative `size`, `Orientation`)**
   - `100%%` = percentage of parent **minus** this container's `position` offset (e.g. `y = 138` + `height = 100%%` spans to the bottom of the screen: `942 px` at 1080p).
   - `100%` = exact percentage of parent regardless of `position`.
   - Negative `size` (e.g. `height = -40`) means "stop N px before the parent's opposite edge."
   - `Orientation = lower_left` + negative `position.y` anchors footers/bottom panels across all resolutions (`1080p`, `1440p`, `4K`).
   - `clipping = no` is the default unless a scrollbar or `clipping = yes` is set, so overflowing children silently spill outside undersized containers.
4. **`gridboxtype` defaults to horizontal `CENTER`**
   - When `format` is omitted, `gridboxtype` centers slots around `position.x + size.width / 2` (forcing a `slotsize.width / 2` offset hack when `size.width = 0`).
   - **Always set `format = "UPPER_LEFT"`** on new `gridboxtype` widgets so slot 0 starts cleanly at `position`.
5. **`margin`, Z-order, and `alwaystransparent = yes`**
   - On scrollable containers, `margin` insets children and the scrollbar viewport while `background` still spans the full outer `size` (put fixed headers as later siblings outside the scroll container).
   - Later siblings paint on top of earlier ones. Any text, icon, or decorative overlay drawn over a `buttonType` **must** set `alwaystransparent = yes` or it swallows clicks and tooltips.
   - Conversely, a non-clickable `iconType` or `instantTextBoxType` that carries `pdx_tooltip` must **not** set `alwaystransparent = yes`.
6. **`parent_window_name`, tabs, and `scripted_gui` hygiene**
   - **Never chain `parent_window_name` across scripted GUIs.** A scripted GUI cannot attach to another scripted GUI that itself uses `parent_window_name` (HOI4 fails to anchor it and falls back to screen root behind the main window). Always attach all tab and subtab windows directly to the single root `player_context` window (e.g. `economy_window_container`) and control visibility via flags/variables.
   - **`<name>_visible` does nothing on a `containerWindowType`** (seen in-game 2026-12-31: every box stayed visible). It works on icons, buttons and texts. To hide a whole box, make it the entry of a `gridboxtype` whose array has one entry or none, or give it its own scripted GUI. The previewer's `--hide` hides containers anyway, so it doesn't show this mistake.
   - Always put persistent tab buttons in the parent window (`economy_window_container`), not inside child tab containers (where they vanish when that tab hides).
   - Multi-frame tab sprites (`noOfFrames = 2`, e.g. `GFX_eoanbr_header_tab_button1_258x45`) use `frame = 1` (active/raised) and `frame = 2` (inactive/recessed). Use visible-toggled active (`alwaystransparent = yes`, `frame = 1`) + inactive (`frame = 2`, clickable) button pairs, or `properties` `frame`.
   - Every widget referenced by `triggers`, `effects`, or `properties` must have a **unique `name`** within its `scripted_gui` window.
   - Always set `ai_enabled = { always = no }` on UI scripted GUIs.
   - Never use math expressions inside `scripted_gui` triggers or `scripted_localisation` triggers; use plain temp variable effects and guard every division against `0`.
   - If a `scripted_gui` uses `dirty = <var>`, remember to increment `<var>` whenever displayed data changes.
7. **Text boxes (`instantTextBoxType`) and BMFont sizing**
   - `fixedsize = yes` forces single-line display and **truncates with `...`** when BMFont glyph width exceeds `maxWidth`.
   - `fixedsize = no` word-wraps at `maxWidth`.
   - `buttonType` centers `buttonText` vertically and horizontally inside its frame dimensions `(frame_w, frame_h)` using `buttonFont`.
   - In HOI4 localisation, `£` starts a texticon escape; use `££` for a literal pound sign or `[GetCurrencyTextIcon]` for EoaNBR's currency icon.
   - **Never put `\n` immediately after a texticon** (including getters that end in `[GetCurrencyTextIcon]`): Clausewitz eats the following character (destroying the newline!). Always insert a space before `\n` (e.g. `[GetSecDetRetained] \n`), and close `§!` before `[GetCurrencyTextIcon]`.

## 2. Standard Workflow for Building or Editing a HOI4 UI

1. **Plan coordinates on a 1080p grid first**
   - For EoaNBR's `economy_window_container`: `width = 772`, `y = 138` → `942 px` tall at 1080p (`1080 - 138`). Leave bottom `44 px` for the footer (`Orientation = lower_left`, `y = -44`), and make the bottom-most content panels stretch with `height = -40` so taller screens fill cleanly.
   - Check [references/eoanbr_sprites.md](references/eoanbr_sprites.md) before picking sprites or fonts.
2. **Edit `.gui`, `scripted_guis`, `scripted_localisation`, and `localisation`**
   - Keep every widget name unique inside its window.
   - Follow `ui_planning.md` rules where applicable (no placeholders without greying, precomputed/cheap loc, `ai_enabled = { always = no }`).
3. **Lint & render a pixel-accurate preview BEFORE asking the user to launch HOI4**
   - Run the bundled BMFont + 9-slice preview tool (`scripts/hoi4_gui_preview.py`):

   ```powershell
   python ".agents/skills/hoi4-gui/scripts/hoi4_gui_preview.py" `
     --mod-dir toi `
     --gui toi/interface/economy_window.gui `
     --window economy_window_container `
     --child macro_container `
     --hide budget_tab_button_active,macro_tab_button_inactive,states_tab_button_active `
     --screen 1920x1080 `
     --out preview.png
   ```

   Useful flags:
   - `--sample-json sample.json` — substitute dynamic `[...]` loc keys with realistic sample values (supports HOI4 `§G`/`§R`/`§Y`/`§O`/`§g`/`§!` color codes and inline `£<sprite>` / `£<sprite>|<frame>` texticons). Also supports special keys:
     - `"__lists__"`: populate dynamic `gridboxtype` lists with per-item text/sprite overrides (e.g. `{"sales_tax_goods": {"entry_container": "sales_tax_good_entry", "items": [{"sales_tax_good_resource_icon": {"sprite": "GFX_food"}}]}}`). Known `dynamic_lists` in `common/scripted_guis/*.txt` are auto-discovered.
     - `"__bars__"`: set `progressbartype` fill ratios (`0.0..1.0`), e.g. `{"budget_debt_limit_bar": 0.55}`.
     - `"__pies__"`: color 100-slice rotated pie charts by slice prefix, e.g. `{"revpie": [["GFX_pie_chart_segment_dark_blue", 40], ["GFX_working_class_pie_chart_segment", 60]]}`.
     - `"__sprites__"`: override any `iconType`/`buttonType` sprite by widget name.
   - `--list <grid>=<count>` or `--list <grid>=<entry_container>:<count>` — quick CLI list population without a JSON file.
   - `--game-dir "<path>"` — override vanilla HOI4 install path (auto-detects standard Steam paths for vanilla BMFonts, `.tga`/`.dds` fallback, and scrollbars).
   - `--debug-boxes` — draw container (red) and textbox (cyan) bounds to diagnose overlap.
   - `--lint-only` — run structural + BMFont truncation checks without writing a PNG.

   Supported engine features in `hoi4_gui_preview.py`: real BMFont `.fnt`+`.dds`/`.tga` glyphs, inline `£texticons` (with `|frame` and `££` escape), 9-slice `corneredTileSpriteType`, `progressbartype` bars, `rotation` + `centerPosition = yes`, recursive container & icon `scale` (including 100-slice pie charts), dynamic `gridboxtype` lists, `Orientation` (`upper_left`/`upper_right`/`lower_left`/`lower_right`/`center`) + `origo`, and HOI4 scrollbars (`right_vertical_slider`, `bottom_horizontal_slider`) with viewport clipping when content overflows.

4. **Inspect the rendered PNG yourself**
   - Read the generated PNG with your image-reading tool. Check:
     - Zero `Errors` and zero `TRUNCATED` / `OVERFLOW HEIGHT` warnings from the script.
     - Headers and sub-cards clear ornate corner flourishes (`GFX_tiled_bg_gold_trim_3`).
     - No overlapping text, cramped columns, or divider lines touching bottom frames.
     - Correct vertical alignment in buttons and rows.
   - Iterate until the preview is clean.
5. **Validate script syntax**
   - In EoaNBR, run `.\redux-eco-sim\bin\ecosim_cli.exe check --parse-only --mod-dir toi` to verify zero parse errors in `common/scripted_guis` and `common/scripted_localisation`.
