# EoaNBR Economy UI Sprite & Font Geometry Reference

Measured directly from `.gfx` definitions, `.dds` alpha bounds, and `.fnt` BMFont headers. Always re-measure any new sprite with Python/PIL before using it.

## 9-Slice Tile Sprites (`corneredTileSpriteType`)

`corneredTileSpriteType` stretches to the container's `size` using `borderSize`. Keep container dimensions `>= 2 * borderSize` (except thin divider strips where collapse is intentional).

| Sprite | Texture | Tex Size | `borderSize` | Hidden Geometry / Placement Rules |
|---|---|---|---|---|
| `GFX_eoanbr_tiled_plain_bg2` | `tiles/eoanbr_tiled_plain_bg2.dds` | 182×186 | 32×32 | Main dark green economy window backdrop (`economy_window_container`). |
| `GFX_tiled_bg_gold_trim_1` / `_2`, `GFX_tiled_bg_silver_trim_1` / `_2` | `tiles/tiled_bg_*_trim_1/2.dds` | 190×192 | 16×16 | Clean slim gold/silver frames (corner ornament ~14×14, 2 px outer pad on L/T/B). Works cleanly down to `32×32`. |
| `GFX_tiled_bg_gold_trim_3` (`_green`, `_red`), `GFX_tiled_bg_silver_trim_3` | `tiles/tiled_bg_*_trim_3*.dds` | 190×192 | 40×40 | Ornate corner filigree extends ~24–28 px inward at all 4 corners; ~2 px transparent outer edge (`opaque x=2..189, y=2..189`). Adjacent cards should overlap by **4–6 px** (`x=2, w=386` next to `x=382, w=386`) to remove dark seams. Inset inner header pills (`x=28, w=card_w-56`) and bottom sub-cards (`x=22`, ending `>=18 px` above bottom) so they do not clip the corner flourishes. |
| `GFX_tiled_header_gold_trim_1` | `tiles/tiled_header_gold_trim_1.dds` | 184×184 | 10×10 | Clean gold-bordered rounded pill/card; opaque edge-to-edge. Works cleanly at `height >= 20` for headers, KPI cards, subtab bars, and footers. |
| `GFX_tiled_header_gold_trim_2` | `tiles/tiled_header_gold_trim_2.dds` | 184×184 | 40×40 | **Has a baked-in ~32 px gold header band inside the top 40 px border slice.** Use for cards that want a built-in title bar (`height >= 80`; title at `y=5..7`, body starting at `y=36`). |
| `GFX_tiled_header_gold_line_horizontal` | `tiles/tiled_header_gold_line_horizontal.dds` | 190×192 | 20×20 | **Completely transparent except for a thin gold line 5 px from the bottom edge (`y=183..187`).** Use on row containers (`height=34..41`, stepped by `30..36 px`) to draw a bottom divider. Omit on the last row of a card so it does not touch the bottom border. |
| `GFX_tiled_header_gold_line_vertical` | `tiles/tiled_header_gold_line_vertical.dds` | 190×192 | 20×20 | **Completely transparent except for a thin vertical gold line 5 px from the right edge (`x=183..187`).** Needs `width >= 40` (`2 * borderSize.x`) and `alwaystransparent = yes` on its `background` so it does not swallow clicks; the visible line lands at `x + width - 5`. |
| `GFX_tiled_bg` | `tiles/tiled_bg.dds` | 192×192 | 64×64 | Legacy dark panel tile (`state_economy_window_container`). |
| `GFX_tiled_header_1` | `tiles/tiled_header_1.dds` | 77×38 | 8×8 | Legacy section title tile. |

## Fixed-Size Sprites (`spriteType` — NEVER stretch on `background`)

| Sprite | Native Size | Frames | Notes |
|---|---|---|---|
| `GFX_eoanbr_header_tab_button1_258x45` | 516×45 | 2 (`258×45` each) | Frame 1 = active/raised tab with bottom flare; Frame 2 = inactive/recessed. Opaque `y=4..40`. Three tabs tile across 772 px at `x = 0, 257, 514` (`y = -3`). |
| `GFX_eoanbr_header_tab_button_128x45` | 256×45 | 2 (`128×45` each) | Same 2-frame tab style at half width; opaque `y=2..44`. Four subtabs = 512 px wide. |
| `GFX_budget_inactive_button_large` / `_empty_` / `_medium_` | 30×30 | 1 | 5-level budget buttons (`step x = 30`). |
| `GFX_button_94x31` | 94×31 | 1 | Small action button (`Select Goods`). |
| `GFX_button_steel_orange_252x35` | 252×35 | 1 | Scrollable picker list row (`sales_tax_goods_menu_entry`, `construction_entry`). |
| `GFX_building_construction_background` | 286×447 | 1 | Popup list panel backdrop (`sales_tax_goods_menu`, `building_construction_container`). |
| `GFX_economy_graph_background` | 414×114 | 1 | 10-year quarterly graph frame: 7 px border all around a **400×100** plot (`40 × 10 px` segments). Place `gridboxtype` (`format = "UPPER_LEFT"`) at `bg + (7, 7)`. |
| `GFX_economy_graph_small_background` | 370×110 | 1 | Smaller state graph frame (`37 × 10 px` segments). |
| `GFX_econ_line_graph_segment_gray` / `_green` / `_red` | 10×100 | `progressbartype` (shader `line_graph_2.lua`) | TNO line graph segment driven by `properties = { frame = segment_value }`. `_gray` is EoaNBR's default; `_green` / `_red` are TNO imports. |
| `GFX_idea_steady_growth` (and other 6 cycle ideas) | 64×64 | 1 | `free_fall`, `depression`, `recession`, `stagnation`, `steady_growth`, `fast_growth`, `economic_boom`. |
| `GFX_pie_chart_segment` | 1024×1024 | 1 | 100-slice rotated pie chart (`scale = target_px / 1024`). |

## Fonts (BMFont `.fnt` + `.dds`/`.tga`)

Mod fonts live in `toi/gfx/fonts/` (`eoanbr_fonts.gfx`); vanilla fonts live in `<HOI4>/gfx/fonts/` (`core.gfx`).

| Font | Face & Weight | `lineHeight` | Typical Role |
|---|---|---|---|
| `vic_36` / `vic_36s` | Adobe Garamond Pro (regular) | 36 | Major section headers (`REVENUE`, `EXPENDITURE`) |
| `vic_26s` | Adobe Garamond Pro (regular) | 26 | Large numeric totals / sub-banners |
| `vic_22s` | Adobe Garamond Pro (regular) | 22 | Highlighted phase titles, group headers |
| `vic_20s` | Adobe Garamond Pro (regular) | 20 | Card titles, top-level scope tabs (`Budget`, `Macro`, `States`) |
| `vic_16s` | Adobe Garamond Pro **Bold** | 16 | Subtab labels (`General`, `Sectors`, `Finance`, `Companies`) |
| `hoi_24header` | HOI Header | 24 | Headline totals |
| `hoi_18mbs` | Ubuntu **Bold** + shadow | 18 | Primary numeric values in rows & cards |
| `hoi_16mbs` | Ubuntu **Bold** + shadow | 16 | Row labels, table cells, tooltips, footer |
