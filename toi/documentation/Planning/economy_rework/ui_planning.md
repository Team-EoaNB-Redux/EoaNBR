# Economy UI plan

**Status (2026-11-14):** Strat answered UQ1–UQ16 and corrected the budget header, the funding lines, sorting and the Macro tab on 2026-11-13, then answered UQ17–UQ25 on 2026-11-14. The plan below follows those answers, and §9 records them as **Decided**. One question, UQ26, is open, and the plan is written as if its recommendation is taken. Mechanic decisions live with the work that builds them: the funding effects and sector subsidies in M13, player downsizing in the backlog, and the rest of the companies work in M15.

**Sources.** The mockups in this folder set the look and the rough layout: `budget_window.png`, `macro_window.png`, `financial_system_window.png`, `companies_window.png`, `industries_window.png` and `global_economy.png`. They were drawn from prompts written before the rework, which are kept word for word in the appendix.
- **Where a mockup disagrees with the rework, the rework wins:** the spec (`EOANB_Redux_Economy_Redesign_Updated.md`), `decisions.md` and the milestone files.
- **A system that isn't built yet is not a disagreement.** Its block stays in the layout, greyed, so the layout never has to be planned again when the system arrives (Strat, 2026-11-13). Only what a decision removed is cut: pop savings (Q15), cash reserves (Q21) and per-state goods and trade (Q89). "Show on map" is also cut, because no script effect can move the camera.
- Each tab section ends with what changed from its mockup and why.

**How to use it.** Build in the order of §8. Each phase (U0–U5, then the parts tied to later milestones) is a self-contained piece of work for a fresh session: read §2 and §3, then the phase's own section.

## 1. Scope

The top tabs are scopes and the subtabs are sections within a scope (UQ1).

| Tab | Scope | Subtabs | Mockup | Phase |
|---|---|---|---|---|
| Budget | the country's finances | — | `budget_window.png` | U1 |
| Macro | the country's economy | General, Sectors, Financial System, Companies | `macro_window.png`; Sectors has none; `financial_system_window.png`; `companies_window.png` | General U4; Sectors U2; Financial System with M11–M12; Companies with M10 |
| States | the country's states | none: a list and a side panel (§6) | Strat's approved mockup | U3, built 2026-12-23 |
| Global | the world economy | Overview, Industry, Finance, Companies (UQ21) | `global_economy.png` | U5 |

There's also one side panel for details (§3.1) and a few popups.

**Out of scope, left as they are:** the trade and market screens (`countryinternationalmarketview.gui`, the `trade_tab` and `market_tab` scripted GUIs), apart from receiving the tariff controls (§4.1, UQ19); and the topbar, apart from pointing its buttons at the new window.

**Replaced and deleted** (Q4):
- `state_economy_window`, the state economy window, and its two popups. The States tab replaced it on 2026-12-23, and it was deleted on 2026-12-25 with everything only it used.
- `country_economy_window`, the old budget window, once U1 does everything it does.
- `population_economy_window`, which despite its name is an old economy overview: a GDP graph, investment opportunities, national opportunities and the MVP companies list. It goes once U4 is in: General takes the graph, Sectors the opportunities (M09) and Companies the list (M10).

## 2. Rules for every window
1. **National first** (spec §1, §20). The player decides about the country, and Macro → Sectors is where industry is decided. The States tab explains and diagnoses, and carries the actions on one state-industry.
2. **Everything planned has its place** (UQ14). A block or control for a system that isn't built yet is in the layout from the start, greyed, with a tooltip naming its milestone, or "not built yet" for the systems with none (§8.1). A greyed figure reads "–". No placeholder numbers.
3. **Everything shown is precomputed** (§3.4). Localisation never loops over states, and nothing evaluated every frame does either.
4. **Money** is shown in pounds at the code's scale (1,000 = £1M), per month, as the game shows it now (UQ3). Green is income or good news, red is cost or bad news.
5. **Controls call wrappers:** `set_budget_level` (§3.5), `construct_x_industries`, `downsize_x_industries` (§6.5), the borrow and repay windows. A control never writes a simulation variable directly.
6. **The AI never runs UI code.** Every scripted GUI has `ai_enabled = { always = no }`, and refresh effects run only for players. The AI uses the same budget levels as players, through its own effect (`ai_budget`).
7. **The script rules still apply.** The getters are triggers, so no math expressions in them or in `visible` and `*_enabled` triggers. Guard every divide. Stage `arr^i` into a temp before using it.
8. **No dropdowns.** Lists sort by clicking a column's header, filters are rows of buttons, and graphs switch metric by clicking the figure or a button (Strat, 2026-11-13).
9. **Tooltip colors** (Strat, 2026-12-26). The label is white and its value is colored: `Label: §Yvalue§!`, yellow unless green, red or light blue says more. No white values, and never a colored label before a value (`Shortage: §R55%§!`, not all of it red). A yellow heading only names something the figures below don't: a country, an industry, an action. One figure needs none. Three traps:
   - A `%` typed after a signed number stays white. Put it in the format: `[?x|+=%%1]`.
   - A currency icon eats the character after it. Leave a space before `
` and before the `§!` that ends its color.
   - A tooltip that ends on an icon needs ` 
£` at the end, or the line above the delayed text joins the last line.

## 3. The frame (U0)

### 3.1 Size and grid
- `economy_window_container` is 772 wide and runs the height of the screen from y = 138, sliding in from the left, as now. Content uses two 386-wide columns or one 772-wide block.
- Top to bottom: the tab bar (40 px, as now), a subtab bar on tabs that have subtabs (30 px), the content, and a footer (44 px). At 1080p that leaves about 858 px for content without subtabs and 828 px with them. Every tab must fit there at 1080p; long lists scroll inside their own block, never the whole tab.
- **No title banner.** The mockups' banners cost about 100 px the window doesn't have. The tab bar is the header.
- **Footer**, on every tab: GDP, GDP growth (year on year), treasury and net budget, each with a tooltip.
- **Side panel** `economy_detail_container` (UQ13): 386 wide, the window's height, docked to the window's right edge (x = 766). One panel serves every detail view (sector, state-industry, company), switching on `eco_ui_detail`. It has its own close button and closes with the window.
- **Popups** (borrow, repay, pickers, budget policy) are small centred windows, like the existing borrow and repay windows.

### 3.2 Containers and scripted GUIs
Each child is its own top-level `containerWindowType` in `interface/economy_window.gui`, attached with `parent_window_name`, as `budget_container` is now. The scripted GUIs go at the end of `common/scripted_guis/economy_and_demographics.txt`, beside `economy_window` and `budget_window`.

| Container | Parent | Visible when |
|---|---|---|
| `economy_window_container` | — | the `country_economy_view_open` flag (topbar) |
| `budget_container` | `economy_window_container` | `eco_ui_tab = 1` |
| `macro_container` | `economy_window_container` | `eco_ui_tab = 2` |
| `macro_general_container`, `macro_sectors_container`, `macro_finance_container`, `macro_companies_container` | `macro_container` | `eco_ui_macro_subtab` = 1, 2, 3, 4 |
| `states_container` | `economy_window_container` | `eco_ui_tab = 3` |
| `states_list_container` | `states_container` | always: the list stays while the subtab changes |
| `states_overview_container`, `states_industries_container`, `states_population_container` | `states_container` | `eco_ui_states_subtab` = 1, 2, 3 |
| `global_container` | `economy_window_container` | `eco_ui_tab = 4` |
| `global_overview_container`, `global_industry_container`, `global_finance_container`, `global_companies_container` | `global_container` | `eco_ui_global_subtab` = 1, 2, 3, 4 |
| `economy_detail_container` | none (top level) | the window is open and `eco_ui_detail > 0` |

**Fixes to the current files:**
- The tab buttons sit inside the tab containers (`macro_tab_button` in `macro_container`, `states_tab_button` in `states_container`, and the budget's is commented out), so each one vanishes whenever its own tab is hidden. Move them all into `economy_window_container`.
- Four tabs across 772 px need 193-wide buttons; the current sprite, `GFX_eoanbr_header_tab_button1_258x45`, is sized for three. The subtab bars have up to four buttons too, so a 193 × 30 version serves them.
- `states_container` keeps its name: it was always the States tab (UQ2).
- `budget_window`'s `visible` checks two flags. Switch every tab to `eco_ui_tab`.
- The topbar flag opens the old budget window and the new one together. Give the old one a debug-only flag while U1 is built, and delete it when U1 is done.
- The revenue rows are written out by hand, ten buttons each. Replace them with the list row of §3.5.

### 3.3 UI state
Variables on the player's country (`ROOT` in `player_context`). Variables rather than flags, so two tabs can't be open at once. Each tab remembers its own subtab.

| Variable | Holds |
|---|---|
| `eco_ui_tab` | 1 Budget, 2 Macro, 3 States, 4 Global |
| `eco_ui_macro_subtab` | 1 General, 2 Sectors, 3 Financial System, 4 Companies |
| `eco_ui_states_subtab` | 1 Overview, 2 Industries, 3 Population |
| `eco_ui_global_subtab` | 1 Overview, 2 Industry, 3 Finance, 4 Companies |
| `eco_ui_detail` | 0 closed, 1 sector, 2 state-industry, 3 company |
| `eco_ui_sector` | the selected sector's token |
| `eco_ui_state` | the selected state; the capital when the tab first opens |
| `eco_ui_industry` | the selected industry's token in `eco_ui_state` |
| `eco_ui_company` | the selected company's id (M10) |
| `eco_ui_<list>_sort`, `eco_ui_<list>_sort_asc` | each list's sort column and direction (§3.5) |
| `eco_ui_<list>_filter` | each list's filter |
| `eco_ui_budget_collapsed@token:<group>` | an expenditure group folded to its heading |
| `eco_ui_graph_metric` | the Macro indicators graph's metric |

### 3.4 Where each figure comes from
Every table below marks its source:
- **Stored:** a variable the monthly tick sets. Read it directly.
- **Loc:** worked out in scripted localisation from stored values, one entry at a time: a ratio, a short sum, or a loop over one sector's methods. Never a loop over states.
- **Refresh:** built by a UI refresh effect. That covers every list, every sort, and any total that loops over states or countries.
- **New:** a value the tick doesn't store yet, which the phase adds.
- **Mxx:** arrives with that milestone. Greyed until then.
- **Later:** planned, but in no milestone yet (§8.1). Greyed until then.

**Refresh effects** live in a new file, `common/scripted_effects/_economy_ui.txt` (UQ15). The entry point, `eco_ui_refresh`, dispatches on the tab and subtab to `eco_ui_refresh_budget`, `_general`, `_sectors`, `_states`, `_state`, `_global` and `_companies`. Refresh effects:
- run when the window opens, when the tab or subtab changes, when an entry is selected, when a sort or filter changes, and once a month for each player whose window is open (one call at the end of `_country_advance_time`, behind `is_ai = no` and the open flag);
- write only `eco_ui_*` variables and arrays on the player's country, so they can't change the simulation;
- stay cheap. The biggest, the Global refresh, visits each country's sectors once.

### 3.5 Components

**List row.** Lists of like entries (sectors, states, industries, companies) are dynamic lists over an `eco_ui_*` array, with one entry container per list. The entry's value is `v`, as in the state screen's `building_container`: localisation reads `[?sector_revenue@var:v]`, and triggers set `industry_token = v` before calling a getter. Click effects receive `v` too, so one container serves every row. **The budget's rows are hand-built instead** (Strat, 2026-11-25): its rows differ in size and contents, and only a gridbox gives evenly sized entries.

**Sortable columns.** Each sortable column's header is a button. Clicking it sorts the list by that column, largest first; clicking the sorted column again reverses it. The sorted column's header shows ▼ or ▲. The click sets `eco_ui_<list>_sort` (the column's number in that list's table) and `eco_ui_<list>_sort_asc`, then calls the list's refresh. `eco_ui_sort` sorts `eco_ui_sort_in` into `eco_ui_sort_out` by selection sort, with the key worked out per entry by the caller's branch for that column. About 30 sectors or 60 states makes under 4,000 comparisons, run on a click.

**Filter buttons.** A row of toggle buttons, "All" first, the active one lit. Clicking one sets `eco_ui_<list>_filter` and refreshes the list.

**Budget levels.** The percentage sliders are scrapped (UQ4). Every adjustable line, in the budget and elsewhere (minting, tariffs, grants, subsidies), works the same way:
- **Level:** `budget_level@token:<line>`, 0–4 (very low to very high). M (2) by default.
- **Band:** laws set each line's base min and max through modifiers, as `budget_clamp` works out `<line>_min` and `<line>_max` now. The modifier names are per line, so the band code stays one block per line.
- **Spread:** five weights per line, `global.budget_level_weight@token:<line>^0` to `^4`, give each level's place in the band. They needn't be even: 0, 0.15, 0.35, 0.6, 1 is as valid as 0, 0.25, 0.5, 0.75, 1.
- **Value:** `budget_value@token:<line>` = min + weight × (max − min), set in `budget_update` each month and on a click. It replaces the line's `*_percentage` wherever that is read, including the `budgetary_spending` dynamic modifier.
- **What the value means** depends on the line: a tax rate (taxes, tariffs); a share of the line's full cost (maintenance, procurement, research, construction, as the percentage is now); or a **funding factor** on the line's base cost (personnel, administration, the public services). A funding line's base cost is what pops, GDP and manpower set, as now. Its band, for example 80–130%, lets the player fund it beyond the law's floor and fine-tune the spend (correction 2, UQ18).
- Every level is always available. A law that moves the band moves the value with it; the level stays.
- **Players** click a level, which calls `set_budget_level` with `budget_line_temp` and `budget_level_temp`. **The AI** sets levels through `ai_budget`, rewritten to step a line one level at a time, until budget policy (§4.5) replaces it.
- **Buttons:** current (`GFX_budget_<level>_button_large`), available (`GFX_budget_inactive_button_large`), and greyed while the line's mechanic isn't built (`GFX_budget_empty_button`, with a large version made if the size differs).
- **Tooltips:** each button gives the level's value, the line's amount at that value (estimated from this month's base), and the line's effects at that level.
- **Read-only rows** use the same row with the buttons hidden: `global.budget_line_adjustable@token:<line> = 0`.
- **Pickers.** Some lines also choose what they apply to (the budget prompts' notes): sales tax chooses the goods it's charged on (built, 2026-11-25: `sales_tax_exempt@`, `sales_tax_goods_menu_update`), and industrial subsidies the sectors it subsidises (UQ20). A small button at the row's end opens a picker popup with a checkbox per good or sector. Each picker is greyed until its milestone. The development fund has no picker: its controls leave the budget (UQ27).
- **Deleted with the sliders** (Q4): the `change_*` effects, `*_percentage`, `*_percentage_actual`, `*_slider_pos`, and the slider GUI. `ai_budget` (in `_economy_main.txt`) is the only script that calls `change_*` outside the old window.

**Line graph.** Reuse the TNO-style renderer behind `econ_rerender_country_gdp_graph` and `econ_rerender_country_budget_graph`, which turns a history array into line-segment frames in a dynamic list. Make it one effect, `eco_ui_render_graph`: it reads `eco_ui_graph_in` and writes the min, the max and the frames into `eco_ui_graph_out`. Each graph copies the result into its own frames array, since a dynamic list binds one array name. The graphs: Budget debt-to-GDP and net budget, the Macro indicators, the selected state's GDP, and world GDP.

**History arrays.** Kept for every country, so a tag switch still has history, and appended in the statistics block of `_country_advance_time`.
- Existing: `gdp_amount_quarterly` (41 quarters, seeded at startup), `net_budget_array` (33 months), and each state's `gdp_amount_array` (38 months).
- New, quarterly, appended with `gdp_amount_quarterly` and seeded flat at startup: `gdp_per_capita_quarterly`, `unemployment_quarterly`, `inequality_quarterly`, and `inflation_quarterly` with M12.
- New, monthly: `debt_to_gdp_array` (33 months, like `net_budget_array`), and `global.world_gdp_history` (one value a month, written by the tick host).
- New, yearly: `global.world_category_output_last_year@<category>`, for the world industry's growth (§7).

**Pie chart.** Reuse the 100-slice pie of `create_pie_chart_revenue`, with slot colours from `GetValueToBudgetPieSegment`. It has seven colours, enough for the six sector categories. Each legend icon takes its slice's colour, so the pie needs no labels (the idea from the budget prompts). The segment sprite is 1024 px, so each pie sets its own `scale`.

**Money format.** One scripted localisation, `GetEcoMoney`, reading `money_temp`: £K under £1M, £M with two decimals up to £1,000M, £B above. Negative amounts show in red. Build it on the existing currency helpers (`GetCurrencyTextIcon` and the rest), so other currencies can plug in after M12.

**Greyed block.** A block, row or control for an unbuilt system shows its frame, title and buttons, greyed, with figures reading "–" and the tooltip "Arrives with <system> (Mxx)" or "Not built yet".

### 3.6 Style
Reuse what `economy_window.gui` already uses:
- Backgrounds: `GFX_eoanbr_tiled_plain_bg2` for the window, `GFX_tiled_bg_gold_trim_3_green` and `_red` for revenue and expenditure, `GFX_tiled_bg_gold_trim_3` for neutral blocks.
- Headers and rows: `GFX_tiled_header_gold_trim_1` for column headers, `GFX_tiled_header_gold_line_horizontal` for rows, 30–36 px tall.
- Fonts: `vic_36` or `vic_18` for block titles, `hoi_24header` for headline numbers, `hoi_18mbs` for values, `hoi_16mbs` for labels.

### 3.7 U0: build and done when
**Build:** the containers and parents above; the tab and subtab bars; the footer; the side panel shell; the UI state variables; `_economy_ui.txt` with `eco_ui_refresh`, the sort and the graph renderer; `GetEcoMoney`; the list row, sortable header and filter button containers.

**Done when:** every tab and subtab opens and closes without another showing; each tab comes back on the subtab it was left on; the side panel opens and closes; the footer shows live values; `error.log` has nothing new from the GUI files.

## 4. Budget tab (U1)
**Spending works since 2026-12-28** (simulator-tested and previewed, in-game check pending). Every spending line has five level buttons, its real cost, and a tooltip with what it does now. A level's tooltip gives its money a month, the change from now, its effects and its political power a day, on taxes too (since 2026-12-31, `eco_ui_refresh_budget`). The groups add up to the total: Maintenance and Operations are separate lines, Law & Order no longer includes Intelligence, and Other Spending no longer includes Patronage.
- **Industrial** has a second row: how many sectors share it, and Select Sectors, which opens a list to tick (`budget_sectors_menu_container`), the same setting as Macro → Sectors. Its cost includes grants to single companies. Laws can forbid it.
- **The pie charts** have tooltips with the breakdown (2026-12-31). Asset tax has a slice of its own, and the expenditure slices are the same five groups as the headings, in the colors of the tooltip's text.
- **Credit Rating** shows AAA to SD from `credit_rating_interest`, what lenders abroad add for debt.
- **The M13 test panel is gone.** Tariffs have two rows on the Trade screen since 2027-01-01 (every good at once), until that screen is rebuilt. Bankrupt and Budget Policy stay gray until those exist.
- Tested by `redux-eco-sim/tools/test_budget_tab.py`, which runs the buttons and the sums.

The plan below is the original one.

```
┌──────────────── REVENUE ─── 386 ─────┬────────────── EXPENDITURE ─── 386 ───┐
│  REVENUE                  ┌───────┐  │  EXPENDITURE              ┌───────┐  │
│                           │       │  │                           │       │  │
│  £92.45M                  │  pie  │  │  £88.73M                  │  pie  │  │
│  a month                  │ 110px │  │  a month                  │ 110px │  │
│                           └───────┘  │                           └───────┘  │
│ Source       VL  L  M  H  VH  Amount │ Line         VL  L  M  H  VH  Amount │
│ Personal tax [] [] [] [] []  £18.75M │ ▼ MILITARY                   £25.60M │
│ Asset tax    (greyed)              – │   Operations   (greyed)            – │
│ ...                       (scrolls)  │   ...                     (scrolls)  │
├──────────────── DEBT ────────────────┼──────────── NET BUDGET ──────────────┤
│ Debt-to-GDP graph  │ Total debt      │ £3.72M surplus  │  2.3% of GDP       │
│ (33 months)        │ Credit rating   │ Net budget graph (33 months)         │
│                    │ Interest rate   │                                      │
│                    │ Interest a month│                                      │
│ [Borrow] [Repay] [Declare bankruptcy]│ [Budget policy]   (M13)              │
├──────────────────────────────────────┴──────────────────────────────────────┤
│ GDP £158.76M · growth +2.4% · treasury £x · net budget +£3.72M              │
└──────────────────────────────────────────────────────────────────────────────┘
```

**The section headers** (correction 1): each is 366 × 120. The title (`vic_36`) sits above the total (`hoi_24header`) in the left 236 px, so a total as long as "£1,234.56M" fits. The pie takes the right 120 px, drawn at 110 px (`scale` 0.107). The row icons carry the pie's colours as its legend.

**Height at 1080p:** 858 px of content. The debt and net budget panels take 250, leaving 608 for each section: 120 header, 26 column header, and 462 for rows, about 14 at 32 px. Revenue's 8 rows fit. Expenditure's 27 rows scroll, and each group heading folds its group on a click (`eco_ui_budget_collapsed@`), showing only the group total.

**Rows** are hand-built in the `.gui`, one per line, with a variable per line (`income_tax_level`, `asset_tax_level`, …) and its own buttons in `budget_window` (Strat, 2026-11-25, UQ28). Group headings fold their group with `eco_ui_budget_collapsed@`, which hides the group's rows and moves the groups below up. Every line is listed from U1, built or not; an unbuilt line is greyed (UQ8, UQ14).

### 4.1 Revenue

| Row | Control | Binds to | Amount shown | Status |
|---|---|---|---|---|
| Personal tax | 5 levels (UQ5: one row) | One level sets all three income brackets, low, middle and high, each from its own band and weights. The brackets are set by the country's mean income, not by class (UQ29), and are applied to each state-class's income: M13's slices (`tax_low_base@`, `tax_middle_base@`, `tax_high_base@` around `tax_average_income` and `income_band_multiple`) | `income_tax_revenue`; the tooltip gives each bracket's rate and revenue, and corruption | Exists |
| Asset tax | 5 levels | the asset taxation law (politics rework) | — | M13 |
| Corporate tax | 5 levels | the corporate tax rate, charged on the sectors' positive profit (Q86) | `corporate_tax_revenue` | Exists |
| Sales tax | 5 levels, and a goods picker | the sales tax rate; the picker chooses the goods it's charged on | `sales_tax_revenue` | Exists, with the picker |
| Tariffs | read-only | import and export duties, set on the trade screen by the market leader (UQ6, UQ19) | `import_tariffs` + `export_tariffs`, split in the tooltip | Exists |
| State enterprises | read-only | — | `state_enterprise_revenue`, dividends on state-owned capacity (Q37, M10) | Exists |
| Seigniorage | read-only; minting is set on Financial System (UQ7) | — | `minting_income`, the minted amount ÷ P (Q49) | Exists |
| Other | read-only | — | `other_revenue`: modifiers (`modifier_revenue`), trade (`trade_revenue`) and, once something records it, income from other countries (the mockup's Diplomacy, UQ8), split in the tooltip | Exists |

The header shows `revenue` and the pie (`create_pie_chart_revenue`, with its slots remapped to these rows).

### 4.2 Expenditure

| Group and row | Control | Binds to | Amount shown | Status |
|---|---|---|---|---|
| **Military** | | | | |
| Operations | 5 levels | — | — | Later |
| Procurement | 5 levels | the share of the army's goods bought | `military_production_resources_spending` | Exists |
| Maintenance and repair | 5 levels | unit upkeep, which buys organisation and morale | `military_spending` | Exists |
| Personnel | 5 levels, funding | a funding factor on the pay of fielded manpower | `military_payroll_spending` | The cost exists; the funding effect M13 (UQ18) |
| Factory contracts | read-only; the law sets the share and the popup the split (UQ9, Q112, Q114) | — | `manufacturing_contract_spending`, contracted factories in use × 100 (Q113) | Exists (M08) |
| **Government** | | | | |
| Patronage | 5 levels | — | — | Later |
| Intelligence | 5 levels | `intelligence_spending_percentage` exists, with no cost or effect, and its buttons are disabled today | — | M13 |
| Administration | 5 levels, funding | a funding factor on the bureaucrats' pay and the per-head and per-GDP costs (Q77) | `administration_spending` | The cost exists; the funding effect M13 (UQ18) |
| Construction | 5 levels | the share of state-paid builds, retools and prospecting funded | `construction_spending` (including projects) | Exists |
| **Public services** | | | | |
| Law and order | 5 levels, funding | a funding factor on its per-head and per-GDP cost | `order_and_intel_spending` | The cost exists; the funding effect M13 (UQ18) |
| Education | 5 levels, funding | as above | `education_spending` | as above |
| Healthcare | 5 levels, funding | as above | `healthcare_spending` | as above |
| Welfare | 5 levels | spec §21.11 | — | M13 |
| Public works | 5 levels, funding | a funding factor on its own per-head and per-GDP cost (UQ26); extra funding speeds construction (UQ18) | — | M13 |
| **Subsidies** | | | | |
| Research | 5 levels | the research share | `research_spending` | Exists |
| Infrastructure | 5 levels | government investment in railways and ports | — | M09 |
| Industrial | 5 levels, and a sector picker (UQ20) | the subsidy rate; the picker chooses the sectors subsidised. There are no sector taxes (UQ20) | the sum of sector subsidies | M13 (Q51) |
| Development fund | read-only | the month's payments to the active development programmes; they're set on Macro → Sectors (UQ27) | the sum of the programmes' monthly payments | M18 |
| Trade subsidies | read-only | set with the tariffs on the trade screen | `trade_subsidy` | Exists |
| **Debt** | | | | |
| Interest | read-only | — | `national_debt_interest` (0 while `global.eco_debt_enabled = 0`) | Exists |
| **Other** | read-only | — | `other_spending`: government-building payroll, modifiers and trade, split in the tooltip | Exists |

**What extra funding buys** (UQ18). Each effect scales with the funding factor, within the band the law sets. M13 adds them, though any can come sooner, since each stands alone:
- Personnel: army morale and recruitable manpower.
- Administration: administrative capacity, and so tax collection.
- Law and order: stability and resistance suppression.
- Education: the qualifications stock's growth.
- Healthcare: population growth.
- Public works: construction speed, of HOI4 buildings (`production_speed_buildings_factor`) and of industries (`industry_construction_speed_factor`).

Until a line's effect exists, its buttons are greyed at M, so a click never costs money for nothing.

The header shows `spending` and the pie (`create_pie_chart_spending`, remapped to these groups).

### 4.3 Debt panel

| Element | Source | Status |
|---|---|---|
| Debt-to-GDP graph | `debt_to_gdp_array`, from `debt_to_gdp_ratio` | New |
| Total debt | `debt_to_national_bank_k` + `debt_to_foreign_countries_k`; the tooltip lists foreign debt by creditor (`debt_to_bank_k@<tag>` over `debt_to_bank_country`) | Stored |
| Credit rating | the borrower premium of Q72 | M11 |
| Interest rates | `domestic_interest_rate`, `foreign_interest_rate` | Stored |
| Interest a month | `national_debt_interest` | Stored |
| Debt level | `debt_level` against the bankruptcy threshold (above 49.9, about 200% of a year's GDP) | Stored |
| Borrow, Repay | open the Government Debt side panel (`economy_debt_container`, 2027-01-01): a list of lenders, an amount, and what it does to interest, debt and the treasury. It replaced `country_borrow_money_window` and `country_repay_debt_window` | Built |
| Declare bankruptcy | a voluntary default (spec §21.12) | M13 |

While debt is switched off, a one-line note says so, and the interest figures read 0.

### 4.4 Net budget panel

| Element | Source | Status |
|---|---|---|
| Net budget | `net_budget`, labelled surplus or deficit | Stored |
| Share of GDP | `net_budget` ÷ `gdp_amount` | Loc |
| Net budget graph | `net_budget_array` | Stored |
| Budget policy | a button that opens the budget policy popup (§4.5) | After M13 |

### 4.5 Budget policy (after M13, UQ10)
From the budget prompts: four doctrines, each a short list of options, plus an automation toggle.
- The doctrines are **fiscal management** (deficits and surpluses), **economic development** (growing the economy), **sociopolitical policy** (social spending) and **military readiness**.
- With automation on, the doctrines set every line's level. Each line has a score; a threshold moves it up a level, and stickiness holds it there (for example, rise to High at +60, fall back to Medium only below +45).
- Development, social and military set the base scores. Fiscal management acts last: under austerity it steps every spending line down and every tax up, one level at a time, until the budget meets its target, so whatever the other doctrines value most is cut last.
- Each option can carry its own modifiers, so the panel isn't wasted space for players who set the budget by hand.
- The AI uses the same system, which replaces `ai_budget`. The funding lines are what give it room to be particular (correction 2).

U1 leaves room for the button, greyed. A starting list of options, for Strat to cut and give modifiers when it's built:
- **Fiscal management:** austerity, balanced budget, steady deficit, expansionary, debt reduction.
- **Economic development:** laissez-faire, infrastructure first, industrial promotion, developmental state.
- **Sociopolitical policy:** night-watchman state, order first, paternalist, welfare state.
- **Military readiness:** demobilised, peacetime, armed peace, rearmament, total war.

### 4.6 U1: build and done when
U1 changes a mechanic as well as the window: the levels replace the sliders (UQ17). Run a simulator A/B as for a milestone.

**Build:**
- The level system of §3.5 in `_economy_budget.txt`: `budget_level@`, the bands (today's `budget_clamp`, renamed `budget_bands_update`), the weights, `budget_value@`, `set_budget_level`. Every reader of a `*_percentage` reads `budget_value@` instead.
- `ai_budget` stepping levels.
- The line tokens in `eoanbr_tokens.txt` (outside the generated blocks); the line lists, line flags and weights in `_economy_setup.txt` with the other budget globals; `debt_to_gdp_array`.
- The tariff and trade subsidy controls on the trade screen (UQ19), as level lines with signed bands whose lowest levels are subsidies, as the sliders can go negative today. Only the market leader can click them. Members copy the leader's levels each month, when `market_prices_monthly` copies prices, and each country still collects duties on its own trade. They move in U1 because U1 deletes the window that holds them. Per-good tariffs (spec §21.4) come later, on the market screen.
- The Budget tab itself; delete the old budget window.

**Done when:**
- Every row marked Exists reads the same value as the old window did.
- At level M, each line's value is today's default rate, so the 60-month A/B run against the pre-U1 baseline differs only where `ai_budget` steps differently.
- A law modifier that moves a band moves the line's value.
- The tariffs work from the trade screen, for the market leader only.
- Every unbuilt line shows, greyed.

### 4.7 Changes from the mockup
- **Minting** moves to Financial System, where its effect on base money is shown beside it (UQ7). Seigniorage stays as a read-only revenue row.
- **Tariffs** stay a read-only revenue row; their controls move to the trade screen, set by the market leader (UQ6).
- **Diplomacy** joins Other (UQ8).
- **Rows the mockup lacks,** because the code has them: Factory contracts (M08), Trade subsidies, and Other spending.
- **The revenue pie** moves from its own block into the section header, beside the title and total, and the expenditure section gets one too.
- "Bureaucracy" is labelled Administration, as in the code.
- **The development fund** becomes a read-only line; its programmes are set on Macro → Sectors (UQ27, M18), so it can't be confused with industrial subsidies.

## 5. Macro tab

### 5.1 General (U4)
**Built 2026-12-21** from Strat's approved mockup (revision 3), which replaced the earlier two-column plan. In-game check pending. Three boxes, icons before words, and no helper text: explanations sit in tooltips, in the house style (§2, rule 9, with the prose in `pdx_tooltip_delayed`).

| Box | What's in it |
|---|---|
| **Top** | the economic cycle with its seven steps (off while `global.eco_cycle_enabled = 0`); eight warning icons (gray, amber, red); the 10-year graph; GDP with its world rank, GDP per head, unemployment, yearly inflation and the Gini, each with its change on a year ago. Clicking a figure puts it on the graph |
| **Production** | where GDP comes from by category (click opens Sectors filtered); the five scarcest and five most oversupplied goods (click opens the biggest producer); investment income → the Investment Fund → what's being built; economic incentives and investor confidence; the Manufacturing Base and its split (click opens the contracts popup); administrative capacity; know-how, grayed (UQ24) |
| **Population and Trade** | one row per class the country has, upper class first and Tribal last: share, population, wealth, unemployment above 5%, and a debt icon above six months of income; literacy, schooling and education; consumer spending and confidence; the market's foreign trade with its top three imports and exports |
| **Population side panel** | `economy_class_container`, opened by clicking a class (not slaves or Tribal pops): population, unemployment and wealth; income and spending by source, rent included; taxes; the five goods it spends the most on; debt; its consumer confidence; its literacy, schooling and higher education against what it has access to, and how many are qualified to move up |

- **Data:** `eco_ui_refresh_general` (`_economy_ui.txt`) works everything out when the tab opens and once a month while it's open, through `eco_ui_refresh_open_tab`. The histories are kept for every country: `inflation_yearly_monthly` monthly, and `macro_history_quarterly` quarterly (`gdp_per_capita_quarterly`, `unemployment_quarterly`, `inflation_quarterly`, `gini_quarterly`).
- **Warnings** (watch / serious): GDP down on a year ago / by 5%; a deficit above 5% / 10% of GDP; debt level above 25 / 40; household debt above 6 / 12 months of GDP; unemployment above 10% / 20%; yearly inflation above 4% / 10%, or below -2% / -5%; a Gini above 0.45 / 0.55. Bubble risk is grayed until M15.
- **Left out:** where GDP goes (the shares never added up), the outlook line, and the price level, exchange rate and banking confidence, which belong to Finance.
- Investor confidence drives how much investors borrow or save (decisions.md, 2026-12-21). Its tooltip shows the pool's borrowing limit, the share of money held back and the cash reserve.

**Changes from the mockup:**
- **Investment opportunities** and **industries under construction** move to Sectors (UQ25).
- **Added:** where GDP goes and where it comes from (the notes' "sectoral composition" and "total investment"), and the classes table (the inequality figure's breakdown).
- The **investment fund** becomes the M09 pools; **attractiveness** becomes the ROI tier on Sectors.
- The **manufacturing index** becomes the Manufacturing Base (M08).
- **Industrial expertise** becomes know-how, greyed until it's designed (UQ24).
- **Resource lack** becomes Shortages, of economy goods.
- **Economic insight** becomes the Outlook line, driven by the warnings.
- The metric **dropdown** becomes clickable headline figures.

### 5.2 Sectors (U2)
**Built 2026-12-21, restyled 2026-12-22** to match General and Finance. The restyle has not been checked in-game yet. The plan below is the original one. What's in the game:

| Box | What's in it |
|---|---|
| **Top** | revenue, operating profit, employed, levels under construction and retooling; a warning icon when a sector owes too much to build (click shows only sectors with problems); the category filters, with the same icons and colors as General's (clicking the open one shows all again); the sector list, sortable by column header |
| **Construction** | what's being built, retooled and prospected, with an icon for the kind of project |
| **Development Programs** | the programs: sector, who it's for, goal, monthly payment, months left (built 2026-12-23, M18); their total; New Program. Right-clicking a sector starts one for it |
| **Side panel, New Program** (`economy_program_container`) | sector (sortable by price, imports and what can be built), recipient, goal, budget and length; then a verdict, the reasons for and against it, what it will likely build with costs and jobs, and up to two suggested changes as buttons |
| **Side panel, a program** (`economy_program_run_container`) | what's paid, spent and left; what it started; what's next, with the same verdict; cancel, with the refund |
| **Side panel, Overview** | revenue and where it goes; what local owners do with their profit; goods; methods, with the government's upgrade buttons; workforce |
| **Side panel, Expansion and States** | capital; debt against the most it can owe; owners; the five biggest states; last month's opportunities, best first (the whole part scrolls) |

Both parts of the side panel end with the subsidy, the target (buttons only when the law allows them) and a new program (M18). Tax, interest, kept profit and dividends are the local owners' only, since companies keep their own accounts.

The national sector screen that M04 still owes, and the place where industry is decided (UQ1, UQ2). Everything it shows has been stored since Q91, and M04's "National sector UI: what a sector screen can show" section gives every source. It also carries the investment that flows into sectors (correction 4).

```
┌──────────────────────────────────────── 772 ──────────────────────────────────┐
│ Output £x · Operating profit £x · Retained £x · Capital £x · Employed 1.2M    │
│ Under construction 12 · Retooling 3                                           │
│ MANUFACTURING BASE  120 factories · civilian 60% · military 30% · naval 10%  [Set] (M08)│
├───────────────────────────────────────────────────────────────────────────────┤
│ [All] [Farming 32%] [Resource 18%] [Factories 30%] [Urban 15%] [Transport 5%] │
├───────────────────────────────────────────────────────────────────────────────┤
│ Sector ▼          Size  Target  Revenue  Margin  Employed  Capital  Building  │
│ (icon) Textile mill 14.0  95% ▲  £2.31M   18%     42.1K    £0.4M     2.0      │
│ ...                                                              (scrolls)    │
├──────────────────────────────────────┬────────────────────────────────────────┤
│ INVESTMENT OPPORTUNITIES       (M09) │ CONSTRUCTION AND RETOOLING             │
│ Sector  State  Tier  Cost  Pool      │ Industry  State  Progress  Left  Payer │
│ (scrolls)                            │ (scrolls)                              │
└──────────────────────────────────────┴────────────────────────────────────────┘
```

The category filter applies to all three lists. Each filter button shows its category's share of national output, so the button row doubles as the composition chart. If the Manufacturing Base strip makes the tab too crowded, it moves to General (UQ9).

| Element | Source | Kind |
|---|---|---|
| Output, operating profit, capital, employed, under construction, retooling | sums over `sectors` of `sector_revenue@`, `sector_profit@`, `sector_capital@`, `sector_working_employed@` + `sector_middle_employed@`, `sector_construction@` and `sector_retooling@` | Refresh |
| Retained, profit tax, dividends | `sectors_retained`, `sectors_profit_tax`, `sectors_dividends` | Stored |
| Manufacturing Base | the factory count against its target, the law's contracted share, and the civilian, military and naval split, with a popup to set the split (UQ9, Q114) | M08 |
| Category filter and shares | `global.building_type@<sector>`: 2 transport, 3 resource, 4 farming, 5 factories, 6 urban; shares from the revenue sums | Stored, Refresh |
| Sector list | `eco_ui_sectors_list`, from the country's `sectors`, filtered and sorted | Refresh |
| Investment opportunities | sector icon, state, ROI tier (Exceptional, Good, Fair, Marginal), cost, and the pool that funds it; sorted by tier | M09 |
| Construction and retooling | every controlled state-industry with `construction@` above 0 or a retool under way: industry, state, progress, months left (`construction_time_left@`, `retooling_time_left@`), cost and payer. Built by looping the player's states, so it costs the AI nothing | Refresh |
| Development programmes | the active programmes (general or sector, objective, sum, months left, monthly payment, money unspent), a button to set one up, and the objective's warnings and recommendations (UQ27). Right-clicking any sector row in the list opens creating a sector program pre-targeted to that sector | M18 |
| Subsidy toggle | per sector, in the sector list and the detail's controls: the same setting as the budget's industrial subsidies picker (UQ30) | M13 |

**Sector list columns,** each sortable (revenue is the default):

| # | Column | Source | Kind |
|---|---|---|---|
| 1 | Sector | icon and name; sorts by name | Stored |
| 2 | Size | `sector_size@`; the tooltip shows `sector_generic_size@`, the rest being companies' | Stored |
| 3 | Target | `sector_utilisation@`. ▲ when `sector_margin@` is above `global.sector_utilisation_rise_margin`, ▼ when it's below 0, – otherwise | Stored, Loc |
| 4 | Revenue | `sector_revenue@` | Stored |
| 5 | Margin | `sector_margin@` | Stored |
| 6 | Employed | working + middle employed. The tooltip gives jobs per class and the wage-weighted employment % | Stored, Loc |
| 7 | Capital | `sector_capital@` (unspent until M09) | Stored |
| 8 | Building | `sector_construction@`, with `sector_retooling@` in the tooltip | Stored |

**Sector detail** (side panel, `eco_ui_detail = 1`), top to bottom:
1. **Header:** icon, name, category, size (generic and companies'), the leading PM and AM.
2. **Utilisation:** the target, where it's heading and why (the margin against the rise threshold and 0, at most `global.sector_utilisation_step_max` points a month), and the band each state works within (`global.local_utilisation_shift`).
3. **Accounts,** monthly: goods revenue (`sector_revenue@` − `sector_transport_revenue@`) and transport revenue, inputs (`sector_inputs@`), payroll, maintenance, operating profit, margin. Then where profit goes: profit tax (`sector_profit_tax@`), retained earnings (`sector_retained@`) into capital (`sector_capital@`), and dividends (`sector_dividends@`, and per size `sector_dividend_per_size@`).
4. **Investment:** capital and this month's retained earnings; the sector's opportunities (M09) and its constructions and retools, both from the lists above; fund expansion (government investment, M09).
5. **Employment:** jobs and employed per class, employment %, and average pay (`sector_payroll@` ÷ employed; in slave states that's pay per worker, not the wage).
6. **Goods:** goods made, per good: `output@<sector>` × `global.building_base_production_amount@<sector>^i`, with its price, value and share of national output (÷ `local_production@<good>`). Goods used: for each method i with a scale, `sector_pm_scale@^i` × the method's input amounts, costed with `method_input_cost@`. Both are Loc, looping over the sector's own methods (14 at most).
7. **Methods:** a bar for each PM and AM in use (`sector_pm_size@^i` ÷ `sector_size@`), the newest unlocked (`latest_production_method@`, `latest_automation_method@`), and each method's tooltip from `get_pm_values` in country scope.
8. **Biggest states:** `sector_states@<sector>`, five rows of state, size, trailing `margin@` and utilisation (`get_industry_utilisation`). Clicking a row opens that state on States → Industries with this industry selected.
9. **Sector-specific:** RGOs show known and potential deposits (`sector_known_deposits@`, which include the worked deposit, and `sector_potential_deposits@`; the worked deposit is the size). Railways and ports show their capacity and transport revenue (`sector_industrial_capacity@`, `sector_shipping_capacity@`, `sector_transport_revenue@`). Every sector shows its transport demand (`sector_transport_demand@`).
10. **National modifiers:** `industry_throughput_factor@`, `industry_output_factor@`, `industry_input_factor@`.
11. **Controls:** whether the sector is subsidised, the same setting as the budget's picker (M13, UQ20, UQ30); a development programme for this sector (M18, UQ27), in place of the old fund expansion button; a target utilisation override (planned economies only, M13).

**Done when:** every sector the country has is listed; filters and column sorts work; the construction list matches the state screens; the detail panel's accounts add up to the sector record; the figures match `read_save.py` on a month-1 save.

### 5.3 Finance (with M11 and M12)
**Built 2026-12-22** from Strat's approved mockup, which replaced the earlier plan of five full-width blocks. In-game check pending. Same style as General: three boxes, icons before words, explanations in tooltips.

| Box | What's in it |
|---|---|
| **Top** | bank status with its five steps; eight warning icons (inflation, weak currency, gold drain, government debt, private debt, bad debts, bank run and bubble risk); the 10-year graph; inflation, currency strength with its world rank, lending rate and bank lending, and the stock market, each with its change on a year ago. Clicking a figure puts it on the graph |
| **Currency** | the currency, its monetary law and who uses it; coins and loans against what the economy needs; gold mined and traded into the reserve; gold cover and currency strength; the five minting levels, with their income and effect on prices; Buy Gold, and Print Money (Suspend Gold under a gold or silver law, Devalue under a peg); government loans abroad, owed and lent |
| **Banking** | base rate → lending rate → credit left; who owes the bank's loans (click opens the side panel); reserves and capital against what lending needs, with the reserve requirement; banking confidence, profit and bad debts; Emergency Loan and Bail Out Banks; the stock market's index, bubble risk, top gainer and top loser (a click opens the company) |
| **Loans side panel** | `economy_loans_container`, opened from a type of borrower: households by class (upper class first), industries, companies, the Investment Fund or foreign governments. The bar shows how close each is to the most it can owe. Clicking a class opens it on General, and an industry in Sectors |

- **Data:** `eco_ui_refresh_finance` (`_economy_ui.txt`), when the tab opens and once a month while it's open. Every control calls `eco_ui_finance_changed` afterwards. `macro_history_quarterly` also keeps `currency_strength_quarterly`, `lending_rate_quarterly` and `bank_lending_quarterly` for every country.
- **Warnings** (watch / serious): yearly inflation above 4% / 10%, or below -2% / -5%; currency strength below 90% / also 5 points down on a year ago; gold leaving / gone within 12 months; debts as on General; bad debts above 1% / 5% of bank capital in a month; banks Strained or Distressed / Critical or Insolvent; bubble risk above 25 / 50, where it can burst.
- **Who controls what:** only the market leader mints, prints and buys gold. An independent central bank sets the base rate and gives emergency loans by itself, and doesn't mint or print for the government. Bailouts always work.
- **Moved to Global:** comparing the world's currencies (Strat, 2026-12-22). Finance keeps only this currency's strength and world rank. The list of the five strongest that used to be here is in the history (`fin_league_grid` and `eco_ui_fin_league`, commit `683536913`).
- **Section titles** (Strat, 2026-12-22): each section of General and Finance has a small gray title, and so do the classes, literacy, schooling and education on General.
- **Left out:** total savings (pops hold none, Q15), foreign capital flows, and the monetary law dropdown, since laws change through politics.

### 5.4 Companies (with M10)
**Built 2026-12-22** from Strat's approved mockup. Its look is approved in-game; the controls aren't confirmed there yet. Same style as General, Finance and Sectors. The parts for shares and strategy were switched on later that day with M15 and M16, and aren't checked in-game yet. The M17 parts (foreign owners, branches, influence, monopolies) were switched on on 2026-12-23, and their look is approved in-game.

| Box | What's in it |
|---|---|
| **Top** | how many companies there are and who owns them (private, public, state, foreign); seven warning icons (bankruptcy, debt, losses, market control, foreign control, complacency and bubble risk); the 10-year graph; revenue, profit, workforce, investment and debt, each with its change on a year ago; the stock market with its top gainer and loser. Clicking a figure puts it on the graph |
| **List** | your companies, foreign branches in your country, and other countries' companies in your market. Your own companies' branches abroad are on their side panels instead. Filters: all, private, public, state-owned or foreign, plus only those building something and only those in trouble. Every column sorts: company, size, market share, revenue, profit, margin, share price against a year ago, debt and what it's building. Clicking a company opens its side panel |
| **New Companies** | what the next company would be (`company_found_candidate`) and how close investors are to having its money |
| **Government** | corporate tax, state companies' dividends and grants a month; Found State Company; the bankruptcy policy (ask me, always close, always bail out, or always reorganize, which needs Debt Restructuring) and Privatize All, the two controls for every company at once |
| **Company side panel** | `economy_company_container`, with each tab a scripted window of its own, as in Sectors. Overview: where its revenue goes, what it keeps and pays out, its savings and debt, its owners as a bar with its share price, its workforce and bonuses. Plants: its holdings and what it's building. Strategy: its behavior (a click orders a state-owned company), complacency, research and the next breakthrough, its influence and the law it backs, its monopoly (Grant or End), its foreign branches or, for a branch, its parent (a click opens either), and its departments. Below: grants (5 levels), Nationalize or Privatize, Buy and Sell shares, Bail Out and Close Down. A foreign company shows a note instead of the controls |
| **Found State Company side panel** | `economy_found_container`: pick an industry, sorted by price, then a state, then Build a Plant or Buy Part of a Plant |

- **Data:** `eco_ui_refresh_companies` and the effects beside it (`_economy_ui.txt`), when the tab opens and once a month while it's open. Every control calls `eco_ui_companies_changed` afterwards. The country's totals come from `companies_totals_update`, and `macro_history_quarterly` keeps them as `companies_*_quarterly` for every country.
- **Warnings** (watch / serious): debt above half its assets (`global.sector_debt_limit`) / above all of them or with unpaid bills, which is bankruptcy; any company making a loss / all of them together; a company with over half its market; an industry foreigners own over 25% / 50% of; complacency above 50 / 75; bubble risk as on Finance.
- **Market share** is of the player's own market, not the world. Global share belongs on Global → Companies.
- **Icons:** a company is its industry's icon with a 26 px badge for its type, ringed in its filter's color (Strat asked for bigger ones, 2026-12-23). Flags in lists are the inline text ones (`[?x.GetFlag]`), not flag widgets. Real logos later, for the famous ones only. The behavior icons are reused mod art (Strat prefers them to the generated set). Bankruptcy is the piggy bank from the USA's Great Depression spirits, without its ribbon (`com_bankruptcy`, `warn_com_bankruptcy`): whole while a company is safe, breaking as its debt grows. On every Macro tab, the top hat is companies, coins falling into hands is a bailout, and the money bag is debt. The hand with banknotes is bank lending.
- **Changes from the old plan:** no grants to all companies (Strat, 2026-12-22), and no region filter beside the Foreign one.
- **The Strategy tab is full at 1080p.** Foreign branches show two rows and departments four, and both lists scroll.
- **Known limits:** the controls act on one click, with no confirmation. The AI doesn't use them.

## 6. States tab (U3)
Built 2026-12-23 from Strat's approved mockup, simulator-tested (`redux-eco-sim/tools/test_states_tab.py`) and previewed. Strat tried it in-game and asked for changes on 2026-12-25: another country's list, the category upgrades, and fixes to wording and layout. Those are built, not yet checked in-game. It replaces the state economy window and its construction and PM list popups. Same style as General, Finance, Sectors and Companies.

**How it opens:** the States tab, the economy button in the map's state window, and the economy button in the construction window (always the player's own list). On the map, a click opens the state and the list of the country that controls it. A right click opens only that list. Other countries' states have no controls.

**Whose list:** `eco_ui_sta_country`, a country (`eco_ui_set_states_country`). It stays until the player picks another or goes back with the arrow (`eco_ui_states_home`), and returns to the player's own when that country has no states left. Money is in that country's currency.

**One state at a time.** The windows are `player_context`. The open state is `eco_ui_state` on the player's country, and only it is worked out in detail, only while the tab is open (`eco_ui_refresh_states`, monthly and after each control). `eco_ui_state` holds a state's scope, which is a negative number: test it against 0, never with `>`.

### 6.1 The list (`states_container`)
- **Top box:** the country's flag and name, how many states it has, a back arrow for another country's list, which to show (All, Core, Colonies), and seven tiles that filter the list. Problems: unemployment (over 5%), crowded transport (over 85% used), industries losing over half their revenue, too few homes (over 5% of city people have no room). Opportunities: free slots, open deposits, construction.
- **Categories:** All shows each state's three biggest industries. A category shows the states that have it, and which kinds.
- **Columns**, each sortable: state (by category), population, GDP, yearly growth, wage, unemployed, transport used, industries, construction. The country's totals stay on top. GDP per head was dropped, because the list was too crowded (Strat, 2026-12-25).

### 6.2 The side panel (`economy_state_container`)
Six views, each a window of its own (`eco_ui_state_view`):

| View | What it shows | Controls |
|---|---|---|
| Overview | GDP over three years and by category, transport with its railway, port and infrastructure, the state category, air bases, anti-air and radar, deposits with their quality | build and cancel railways, ports, infrastructure, air bases, anti-air and radar, upgrade the category, search for deposits |
| Industries | slots, and each industry's size, profit, margin, methods and construction | build one or five (Shift), New Industry |
| Population | classes (with each one's education and who's qualified to move up, and how fast Tribal pops settle, in tooltips), jobs, wage, wealth, debt, literacy, schooling, education, births, deaths and moves a month with their causes (tooltips), cultures and religions. Strat plans to redo this tab | Encourage Settlement |
| An industry | where its revenue goes, workers, methods, owners, construction, its deposit | build, cancel, switch methods, Buy Out, Downsize |
| Land (view 6, `economy_state_land_window`) | homes with the shortage, rent, cost, what's being built and who owns them; farmland with its use, crops, price and rent; forest with logging and the policy in force | Build Homes, Sell State Land, forest policy (Auto, Clear, Keep, Regrow) |
| New Industry | what the state could have: cost and yearly return, the best first, with the reason when it can't | build one |

- **Buy Out** takes half of what local owners have. It goes to a state company in that industry, founded if there's none (`company_state_buy_out`).
- **Downsize** takes down up to one level that a state company owns (`company_state_downsize`), with no refund. Others' plants have to be bought first.
- **Switching methods** is paid monthly by the government. A second click stops it.
- **State category:** shows the next category and what it changes. Upgrade starts moving the state up to it, or stops that (`economy_overview.md`, "State categories"). Its tooltip shows the cost and what the state still needs.
- **Debug buttons** (`is_debug`) sit at the bottom of Overview: pass time, reset, set trade, autobuild.

### 6.3 Tooltips
Since 2026-12-25 they show the figures the old state window's tooltips did (Strat's request), corrected for national sectors:

- **An industry:** each good it makes and uses with what that's worth, transport, jobs by class, revenue, expenses, profit, productivity against the base wage, and what construction is using.
- **A method** (also on Macro → Sectors): goods and workforce changes per K, base productivity, or the base wage at which automation pays off, technologies, and the time, cost and goods of retooling.
- **Building:** investment cost, construction cost, time and goods, at the newest methods.

States keep no figures per good, so `eco_ui_state_industry_facts` works the scales out for the open state only (`eco_ui_in_*@`), and `get_methods_input` / `get_methods_construction_input` read the goods from the methods.

### 6.4 Still to do
- The AI doesn't use Buy Out, Downsize or category upgrades.
- **Land tab, Too Few Homes tile and the Budget's Housing row (Q163–Q176): built 2026-12-29** from the approved mockup, not yet checked in-game. `eco_ui_refresh_state_land` works out the open state's figures. Wood left the deposits list, because forest sets it. The Housing row is grayed out under No Public Housing.

**The window** has a close button (also Escape) and four narrower tabs since 2026-12-25. Global works since 2026-12-26 (§7.0).

## 7. Global tab (U5)

### 7.0 Built 2026-12-26
Built to the second mockup (`Documents/EoaNBR icon drafts/macro_global_mockup.html`), which Strat approved. This replaces the tables in §7.1. Simulator-tested and previewed with simulated figures, not yet checked in-game. The mockup's growth, history, inflation, gold, laws, news and companies were invented, so the real tab shows other figures.

**Where it is**
- `world_update` and `world_news_add` in `_economy_main_rework.txt`: the monthly figures. The header lists every output.
- The Global part of `_economy_ui.txt`: `eco_ui_open_global`, `eco_ui_refresh_global`, sorting, filters and the side panel.
- `global_container` and the `glo_*` windows in `economy_window.gui`, each with its own scripted GUI. `economy_global_panel` is the side panel, with a window for each kind.
- The tab is open while the player's country has the flag `economy_global_view_open`. Leaving the States tab clears it, so any new way out of there has to as well.

**Different from the mockup**
- News shows how long ago it was, not a date: the economy's month is a count of ticks.
- A good's, industry's and company's graph covers 3 years, and a country's 9.
- Growth and changes in a year show a dash until a year is known.
- Methods are listed by name, with how much of the industry uses each.
- A company's share is of its own market. Its panel also has its share of the global industry.
- Stock Exchanges lists only markets with a listed company.
- Your own country's panel has no comparison.
- The fifth highlight in Industries is Most Profitable, the best margin (`global.world_sector_profit@`). It was Least Used, which Strat didn't find interesting.

**To check in-game:** all five subtabs and four kinds of panel, sorting and filters, leaving by every other tab and by the map's buttons, "Show Its States" and "Open" on a company, the pies, and that the new bars show (new sprites need a full restart).

**Strat's changes to the first version:** say Global, not World; the currency icon for inflation and the percent icon for the lending rate (always the same icon for the same thing); subsistence farms and their workforce count in farming; trade joins the goods, with pie charts; no World Confidence.

**Five subtabs** in the style of the other tabs, each row opening a side panel (country, good, industry or company):

| Subtab | What it shows |
|---|---|
| Overview | six global figures that switch a 10-year graph, how much of the world grows or shrinks, the economic cycle (gray until M14), a sortable list of countries or markets with your own on top, Global News |
| Goods & Trade | trade value, its share of global GDP, tariffs, shipping in use, pies of exports and imports by market, the most traded goods; then every good: made, wanted, balance, traded, price against base, the top market, your market's share, with filters for shortages, surpluses, rising prices and Out of Reach. A good's panel lists who makes, wants, exports and imports it |
| Industries | the five categories, five highlights, every industry, sortable |
| Finance | six global figures, Global Gold, then currencies, banks or stock exchanges |
| Companies | totals, ownership (click to filter), the 50 largest, concentration, monopolies, bankruptcies, branches |

**Where the figures come from**
- `global_market_supply@`, `global_market_demand@` and `global_market_price@` on a country are the **trade** figures: they leave out every market it can't trade with (war, embargo, closed economy). The tab must not use them for the world.
- `global.market_supply@`, `global.market_demand@` and `global.market_target_price@` are really global: in the simulator they equal the sum of all 84 markets. They're weekly already.
- The gap between the two is what **Out of Reach** shows.
- `global.gdp` was the sum of GDPs in different currencies, 16% too high in the simulator. Fixed on 2026-12-25: `global_economy_update` changes each market's GDP into the base currency (`market_gdp_base`) and lists `global.markets` by it. The market screen shows both.
- **Trade** is per market, so the pies are too: only the market leader has `export_value`, `import_value` and `trade@`. Exports and imports don't match, because each side's trade is cut on its own when there aren't enough partners. Trade value is the exports.
- **Farming** needs `subsistence_farm` added from the states (`expenses_payroll@`, `pops_employed@token:peasants`): it isn't a sector. Its utilization counts only the farms that sell.

**The calculation:** one effect, `world_update`, at the end of `_advance_time`, so once a month for the whole world. One loop over `global.econ_order_array` that visits each country's sectors and companies once, and stores `global.world_*` in base currency with a yearly history. The window only reads, sorts and changes it into the player's currency when it's opened.

**New ideas in it:** Out of Reach, Global News, Global Gold, growing against shrinking, comparing a country with yours, technology by industry, how much the ten biggest companies hold. They all use figures the game has.
**Later:** a score of economic power, migration between countries, World's Fairs. Who trades with whom can't be shown: markets trade with a global pool, not with each other.

### 7.1 The plan before the mockup
Four subtabs, since the mockup's four sections don't fit one screen at 772 wide (UQ21). The mockup's categories (agriculture, extraction, manufacturing, services, government) become the code's: farming, resource, factories, urban, transport, government, and subsistence.

**Overview**

| Element | Source | Kind |
|---|---|---|
| World GDP, growth, GDP per capita, unemployment | sums over countries of `gdp_amount`, `pops`, `pops_unemployed` and `pops_workforce`; growth from `global.world_gdp_history` | Refresh, New |
| Global inflation | | M12 |
| Global investment | | M09 |
| Global trade volume | from each market's import and export values | M12 |
| World market capitalisation | | M15 |
| Global trend graph | world GDP (`global.world_gdp_history`); the other figures as they get world histories. Clicking a figure switches the graph | New |
| Global economic cycle | a donut of countries per phase, countries in recession, greyed while the cycle is off (M14); the share of world GDP contracting (countries with negative growth), live now | Refresh |
| Markets | one row per market leader: members, market GDP (`market_gdp`), share of world GDP; currency and price level with M12 | Refresh |

**Industry**

| Element | Source | Kind |
|---|---|---|
| Category table | sortable columns: output (revenue), share of world GDP (value added ÷ world GDP), yearly growth (against `global.world_category_output_last_year@`), employment, productivity (output per worker), investment (M09), capacity utilisation (size-weighted target utilisation), and the player's share of world output | Refresh, New, M09 |
| Industrial trends | fastest-growing, largest, highest investment (M09), highest productivity, most overcapacity (lowest utilisation) | Loc, from the table |

**Finance** (M11–M12)

| Element | Status |
|---|---|
| Global financial conditions: credit availability, average policy rate, banking confidence, market volatility (M15), bubble risk (M15), total private debt (Stored now), cross-border lending | M11–M12, M15 |
| Major currencies: currency, issuer, value against base (the strength comparison moved here from Macro → Finance), share of world GDP using it, monetary law, inflation | M12 |
| International banks: bank, home country, foreign lending capacity, foreign loans, confidence, risk status | M11 |

**Companies** (M10)

| Element | Status |
|---|---|
| Global company summary: revenue, profit, investment, employment, number of companies (M10); debt (M11); R&D and market capitalisation (M15) | M10, M11, M15 |
| Largest global companies: company, country, industry, ownership, market cap (M15; size until then), profit, global market share, trend | M10, M15 |
| Global corporate structure: a donut of private, public, state-owned and foreign-owned; the top 10's share; the most concentrated industry; bankruptcy risk | M10 |

**Done when:** the world sums match the sum of the countries in a save; the markets table lists every market leader; the category table's totals match the sum of the countries' sectors.

**Changes from the mockup:** the sections become subtabs; the categories are the code's; the markets table is added. Nothing is cut.

## 8. Build order

| Phase | What | Depends on | Notes |
|---|---|---|---|
| U0 | The frame and components (§3) | — | |
| U1 | The Budget tab, the level system and the tariffs on the trade screen (§4) | U0 | Changes a mechanic: A/B in the simulator. Deletes the old budget window |
| U2 | Macro → Sectors and the sector detail (§5.2) | U0 | Finishes M04's UI |
| U3 | States and the state-industry detail, with Downsize (§6) | U2 | Built 2026-12-23, in-game check pending. The old state window is still to be deleted |
| U4 | Macro → General (§5.1) | U2 | Built 2026-12-21, in-game check pending. `population_economy_window` is still to be deleted |
| — | Macro → Finance (§5.3) | U2 | Built 2026-12-22, in-game check pending. The stock market and bubble risk came on with M15 the same day |
| U5 | Global, Overview and Industry (§7) | U2 | |
| With M08 | The Manufacturing Base strip (Sectors), the factory contracts line, the Capacity figure | M08 | M08 built the popup (`manufacturing_contracts_popup`), opened from the production screen; the Sectors strip opens it too |
| With M09 | The infrastructure and development fund lines; the investment fund; opportunities on Sectors; fund expansion; tiers in the details; global investment | M09 | |
| With M10 | Macro → Companies and the company detail; owners in the state-industry detail; Global → Companies | M10 | |
| With M11 | Financial System's base money, central bank and banking; minting and seigniorage; the credit rating; Global → Finance's banks | M11 | |
| With M12 | The currency block; inflation everywhere; the trade balance; currencies in Global | M12 | |
| With M13 | Asset tax, welfare and intelligence; the funding effects and public works' cost (UQ18, UQ26); the sales tax and subsidy pickers; the sector subsidy toggle; the target utilisation override; ownership actions and direct grants; the bankruptcy button; then budget policy | M13 | |
| With M15 | Stock performance and bubble risk (Finance); shares, valuation, ownership, departments, R&D, behavior and complacency (Companies); market capitalisation and volatility (Global) | M15, M16 | Finance and Companies built 2026-12-22. Global still to do (U5). Branches, influence and monopolies built 2026-12-23 (M17) |
| With M14 | The economic cycle blocks come on | M14 | |

When a milestone from M08 on is next opened, add a UI step to its file that points here.

**Testing.** The simulator doesn't draw the GUI. Run `ecosim_cli.exe check --parse-only` for the script files (effects, scripted GUIs, localisation). The `.gui` and `.gfx` files need an in-game load, then a look at `error.log`. Check figures against `read_save.py` on a save made on the current code. U1 and U3 change mechanics, so they also need a 60-month simulator run compared against a baseline.

### 8.1 Planned, in no milestone yet
These stay greyed, marked "Not built yet", until a milestone takes them on (UQ24):
- **Budget lines:** Operations and Patronage.
- **Figures with no system behind them:** know-how (Strat wants it modelled; its design is open, see the backlog), market integration, net migration between states, and pollution (the backlog's SoL item, Q17).

The companies work after M10 has its own milestone now, M15 (UQ23).

## 9. Questions

### Decided 2026-11-13

**UQ1. Tabs.** **Decided:** four tabs by scope: Budget (country finances), Macro (country economy: General, Sectors, Financial System, Companies), States, Global. Subtabs are sections within a scope.

**UQ2. Sectors before states.** **Decided:** the old Industries tab was the States tab repurposed; States is its own tab, and Sectors goes under Macro.

**UQ3. Monthly or yearly figures.** **Decided:** monthly, as the game shows them now.

**UQ4. Levels and percentages.** **Decided:** the slider and percentage system is scrapped. Laws set each line's base min and max, and the five levels are adjusted positions within that band, not necessarily 0/25/50/75/100. See §3.5.

**UQ5. Personal tax.** **Decided:** one row.

**UQ6. Tariffs.** **Decided:** the controls move to the trade screen, set only by the market leader. The budget shows tariff revenue read-only.

**UQ7. Minting.** **Decided:** on Financial System only, beside what it does to base money, so players see the consequence.

**UQ8. Budget lines with no mechanic yet.** **Decided:** all stay in the UI, greyed, doing nothing until Strat adds their mechanics. Diplomacy merges into Other.

**UQ9. Manufacturing Base allocation.** **Decided:** on Sectors, or on General if Sectors gets too crowded.

**UQ10. Budget policy.** **Decided:** build it later (§4.5).

**UQ11. Financial System.** **Decided:** stock performance and bubble risk stay, greyed. Add base money, base money change from minting, bank capital and the capital requirement.

**UQ12. Companies.** **Decided:** keep the stock market, complacency and the behaviour state in the layout, greyed. Finishing companies is M15 (UQ23).

**UQ13. Side panel.** **Decided:** a detail panel to the right of the main window, 386 wide.

**UQ14. Unbuilt systems.** **Decided:** greyed, for subtabs, blocks and any UI tied to an unbuilt mechanic.

**UQ15. New file.** **Decided:** `common/scripted_effects/_economy_ui.txt` for the refresh, sort and graph effects.

**UQ16. State-industry actions.** **Decided:** expand, downsize, acquire or nationalise, privatise and direct grants are player actions, and stay. Capacity decay is automatic; a player can still downsize an industry separately.

**Corrections, 2026-11-13:**
- The budget sections keep the title above the total, with the pie to the right, and room for both (§4).
- Personnel, administration and the public services keep five levels, to fund them beyond the law's minimum and fine-tune the spend. It also gives the budget AI something to decide (§4.2).
- Lists sort by clicking column headers, not with a dropdown. Category filters stay (§3.5).
- Some investment information belongs on Sectors, and General needed a deeper pass (§5.1, §5.2).

### Decided 2026-11-14

**UQ17. When the levels replace the sliders.** **Decided:** (a). U1 builds the level system (§3.5) on today's law modifiers, and M13 adds effects and new lines on top.

**UQ18. What extra funding buys.** **Decided:** as recommended, except that public works buys construction speed, of HOI4 buildings and of industries, instead of project speed. The list is in §4.2, and M13 builds it.

**UQ19. Tariffs from the market leader.** **Decided:** as recommended. Level lines with signed bands on the trade screen, clicked only by the market leader and copied to members monthly; each country collects its own duties (§4.6).

**UQ20. Industrial subsidies.** **Decided:** subsidies only. The picker marks a sector subsidised or not, and sector taxation is left out. This narrows Q51's "sector subsidies and taxes" for M13.

**UQ21. Subtabs for States and Global.** **Decided:** yes. The state's key indicator stays GDP only.

**UQ22. How a player downsizes.** **Decided:** as recommended: one level of size per click, at once, with no refund; the workers lose their jobs that month; blocked while construction is under way; not used by the AI; content calls `downsize_x_industries`. Strat counts it as an economy question more than a UI one, so the mechanic is a backlog item, built before U3.

**UQ23. The companies work after M10.** **Decided:** a milestone of its own, [M15](milestones/M15_companies_completion.md), which also takes the backlog's reorganisation, shares and valuations item. It runs after M13 and before M14.

**UQ24. Placeholders with no system.** **Decided:** keep them greyed (§8.1). Strat doesn't know yet what industrial expertise should be, but does want know-how modelled, so the placeholder is labelled know-how and the backlog carries its design.

**UQ25. The General and Sectors split.** **Decided:** as laid out. General is the economy's health; Sectors is industry and the investment flowing into it.

### Decided 2026-11-25

**UQ27. The development fund.** **Decided:** it leaves the budget's controls, so it isn't confused with industrial subsidies, and the budget shows it as a read-only line. Its controls go on Macro → Sectors. A player sets up programmes on the model of Geoplanetical's projects: a sum over a number of months, for the general pool (economic growth only) or for chosen sectors (jobs, economic growth or onshoring), with advice by objective. The mechanics are [M18](milestones/M18_development_fund.md); it replaces Q122's development fund level.

**UQ28. Budget rows.** **Decided:** hand-built, not a shared dynamic list: rows differ in size, and only a gridbox gives even entries.

**UQ29. Personal tax brackets.** **Decided:** brackets set by the country's mean income, applied to each state-class's income. M13's slices already do this.

**UQ30. Subsidies on Sectors.** **Decided:** Sectors also has a subsidy toggle per sector, the same setting as the budget's picker, for convenience.

Welfare keeps its five levels (§4.2).

### Open

**UQ26. Public works' base cost.** UQ18 makes public works buy construction speed. A funding factor on the country projects' cost, as the line had before, would cost nothing in a month with no project and still speed construction. The projects' cost is also counted in Construction already (`construction_spending` adds `projects_spending`).
*Recommend:* public works gets its own per-head and per-GDP base cost, as law and order, education and healthcare have, added with its effect in M13. The projects' cost stays in Construction.

---

## Appendix: the mockup prompts
Kept word for word. These are the prompts the mockups were drawn from, written before the rework. Where they disagree with the plan above, the plan wins.

### Budget Tab
**Prompt**
Create a mockup-design for a budget tab for a video game set in the Victorian Era. It should have two main sections for Revenue and Expenditure, as well as a smaller section for debt & the net value. The revenue section should have sections for Personal Tax, Asset Tax, Corporate Tax, Sales Tax, and Minting each adjustable with 5 buttons to set rates (very low, low, medium, high, very high) and a value for each for the amount of revenue from each. There should also be a few other rows for revenues from Public Enterprises, Tariffs, Diplomacy, and one from Other sources, but these are not adjustable and just have a value for revenue from these sources. There should be a pie chart for the distribution of these sources. The Expenditure Section should include mini-sections for Military, Government, Public Services, Subsidies, and Debt. The Military sub-section should include Operations, Procurement, Maintenance & Repair & Personnel, all adjustable like those rows in the tax section. The government subsection containing patronage, intelligence, bureaucracy, construction, again all adjustable. Public services containing Law & Order, education, Healthcare, welfare, and public works, all adjustable. Subsidies containing research subsidies, infrastructure subsidies, industrial subsidies, and a development fund, all adjustable. And finally the debt section should have a Debt to GDP graph, the debt amount, credit rating with the interest rate, and the actual interest amount with buttons to borrow, repay, and/or declare bankruptcy. There should then be a small net budget total, with a net budget graph, and net-budget to GDP.

**Later Prompts**
Okay I'm laying out the tab itself now and I can put the pie charts in the top next to the title header, but then I'm wondering *where exactly* the pie chart would go. One alternative is to put the title on the left side, keep the money amount in the middle, and have a sectioned off area on the right with the pie chart (probably works?). I can't really do a "hover over pie chart, reveal details" thing exactly (I guess I could put the details in a tooltip), but I could color the icons of the sources to the colors of the pie chart. That would make it immediately obvious which section belongs to which.

>insert AI response

Completely forgot about budget management AI. I think I could put that into that section. Basically have a list of automation options like Austerity, Balanced, Expansionary, War Economy, etc. What other options could be included here? Looking for an expansive list (with what emphasis to put on it - aimed usually at a specific goal in mind) that I can cut down to a final set. That and the AI can use this system too.

I think there should probably be a broad set of four doctrine sets you choose from:
Fiscal Management (how you treat deficits & surpluses)
Economic Development (how you treat expanding the economy)
Sociopolitical Policy (how you treat social spending)
Military Readiness (how much emphasis is on military spending)

The overlaps are also on purpose. A developmental state with social welfare running austerity will seek to reduce spending (as austerity is more important in this case). What the AI sets will probably be dependent on a single AI value for each slider, where at a threshold they will adjust it up or down (so the threshold for High might be +60, but you also have a stickiness of 10, so once the AI is on High, to reduce it to Medium it'd have to be at +45).

Economic Development, Sociopolitical Policy, and Military Readiness sorta set the "base" values for that, but fiscal management will allocate resources according to the current policy. Total War might set all military spending to +200, but if the state is running austerity (for whatever reason), that will run a separate value on top of every spending level decreasing it by 1 until it runs a surplus and an increase of 1 for each tax as well. Iterating until it achieves surplus. This would likely mean military spending reduction would be reduced last.

Each could have their own modifiers too, but then you have a toggle for AI control. Just to make it more interesting and not a waste of space if you're manually controlling it.

**Aditional Notes**
There are sections for subsidies & development credits & consumption taxes that should be able to have pop-up windows where you choose which industries/goods are affected.

### Macro Tab
**Prompt**
Okay so my next tabs are nowhere near as organized. To note, I got a little inspired off of that design and so there's going to be more an "Economy" tab with budget, macro, and states tabs underneath that.

The next tab would be Macro to work on, and this section would also have subtabs for "General", "Financial System", and "Companies." So the next focus would be on I think the "General" tab.

I have the following notes on this:
	## General ##
	- Economy Cycle Phase (Economic Boom, Fast Growth, Steady Growth, Stagnation, Recession, Depression, Free Fall)
	- GDP, GDP per capita, Unemployment, Inflation, Inequality
		- One large graph with the option to swap between these metrics
	- Total Investment, Consumer Spending, Import/Export Balance, Sectoral/Industry Composition, Manufacturing Index, Industrial Expertise
	- Consumer Confidence (100.0 default), Investor Confidence (100.0 default), Economic Incentives (100.0 default)
	- Resource Lack 
	- Investment Fund (Current inflow, Spending, Current spending)
	- Investment Opportunities
		- List of opportunities with each Industry Type (w Icon), State, Cost & Current Investment, & Attractiveness (list sorted by attractiveness)
	- List of industries under construction or being retooled
	- Economic Warnings (for the player): Negative Growth, High Inflation, High Deficit, High Govt Debt, High Private Debt, Bubble Risk, High Inequality, High Unemployment

I want you to generate a mockup design for this tab, in a similar style to your previous generation.

### Financial System
**Prompt**
Awesome. Next tab, again generate another mockup design, this time for the Financial System tab. 
	## Financial System ##
	- Currency
		- Current Currency used (Pound, Dollar, Mark, etc.)
		- Commodity Reserves (Typically Gold, sometimes Silver)
		- Money Supply (One value)
		- Money Demand (Driven by GDP of countries that use this currency)
		- Exchange Rate / Relative Value of currency (% of base value)
		- Minting/Money Printing (Adjustable here too. 5 buttons)
		- Current Monetary Law (Commodity Standard vs Dual Commodity vs Fiat vs Pegged vs so on)
		- Inflation/Deflation Rate
	- Central Bank 
		- Discount / Policy Interest Rates (adjustable value. Up and down buttons by 1%)
		- Money loaned to Banking System (Lender of last resort)
		- Can be enabled/disabled due to laws. Status is either Nonexistant (grayed out?), Independent, Inteference, Nationalized
	- Banking System
		- Reserve Reqs (adjustable value. Up and down buttons by 1%)
		- Total Savings (pop-driven)
		- Loan Portfolio: Capacity vs Outstanding
		- Non-performing Loans / Bad Debt Ratio
		- Lending Rate
		- Bank Status (Insolvent, Critical, Distressed, Strained, Solvent)
		- Banking Confidence (100.0 default)
	- Financial Markets
		- Credit Availability (tied to investment. This is like a "total" available)
		- Stock Performance
		- Speculation/Bubble Risk
		- Foreign Capital Flows

### Companies
**Prompt**
Awesome. The next tab is companies. The only additional thing of note here is that the actual image will be wider due to the company detail view, but the tab itself should stay the same size. So I want you to generate a mockup design for the Companies tab & Company Detail view using the following notes:
	## Companies ##
	- Stock Market (Market-level summary)
		- Graph of total market capitalization
		- Volatility %
		- Top Gainer, Top Loser
	
	- Companies
		- Aggregate Company Sats: Total Revenue, Profit, Debt, Investment, R&D, Employment
		- General Grants (adjustable, 5 buttons)
		- Found New SOE Button
		- Filters: Ownership Type, Foreign/Domestic/Both
		- Sort: Industry, Capitalization (default), Profit Margin
		- Summary Cards: Mini-Logo/Icon | Name | Type (Private, Public, SOE) | HQ State | Primary Industry | Market Share | Profit | Profit Margin | Stock Price Trend (arrow) | Complacency % | Current Project (Industry, State, Funding Progress)

	- Company Detail View (Click a company. View off to the side of the tab)
		- Header: Logo/Icon | Company Name | Type | HQ
		- Financials:
			- Revenue / Expenses / Profit breakdown
			- Current Debt
			- Capital Raised via Retained Earnings/Equitiy Issuance/Debt/Government Grants
			- Stock Valuation & Shares: Valuation Formula (Assets + Trajectory + Margins + Modifiers) | Stock Price | Shares Outanding | Ownership % (Private vs State vs Creditors vs Treasury Stock)
		- Operations & Departments
			- Current Project (Industry, State, Cost, Funding Progress, Attractiveness)
			- Active constructions/upgrades
			- List of Departments (One industry focus for each, vertical/horizontal integration bonuses. R&D section for throughput, output, input, construction bonuses, progress to tech bonus)
			- List of branches (Foreign Country, current revenue stream *from* branch, current investment *to* branch, valuation of branch)
		- Actions Menu
			- Purchase Stake
			- Bailout
			- Nationalization
			- Direct Grants (adjustable, 5 buttons)
		- Behavior & Risk
			- AI Behavior State: (Rapid Growth / Monopolization / Optimization / Crisis Management etc.)
			- Compacency Level % (High = more dividends, less risk taking/R&D)
			- Bankruptcy Risk & Status
