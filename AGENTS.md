# AGENTS.md: EoaNBR

Onboarding for coding agents (Codex and Gemini read this file; Claude Code reads it through `CLAUDE.md`). Keep it current: if you change how the economy behaves, update this file and `toi/documentation/economy_overview.md` in the same change.

## What this repo is
- **End of a New Beginning Redux**, a Hearts of Iron IV total-conversion mod with an 1857 start. The mod root is `toi/` (descriptor `toi.mod`), laid out like any HOI4 mod: `common/`, `events/`, `history/`, `interface/`, `localisation/`, `gfx/`, `map/`.
- Most agent work here is on the **custom economy**, led by Strat (GitHub `Strategy-Gamer`). Focus trees, events and the map are ordinary HOI4 modding.
- There's no build step. Loading HOI4 is slow (5–10 minutes), so verify scripts with the headless simulator and verify UI layouts with the GUI previewer before testing in-game.

## Tooling, skills & verification (read first)
1. **HOI4 GUI work (`.gui`, `.gfx`, `scripted_guis`, UI loc):**
   - Use the `hoi4-gui` skill at `.agents/skills/hoi4-gui/SKILL.md` (and measured sprite/font geometry in `.agents/skills/hoi4-gui/references/eoanbr_sprites.md`).
   - Always lint and visually inspect a pixel-accurate BMFont + 9-slice render with `.agents/skills/hoi4-gui/scripts/hoi4_gui_preview.py` before asking Strat to test in-game.
2. **Economy simulator (`redux-eco-sim/`, gitignored separate repo):**
   - `redux-eco-sim/bin/ecosim_cli.exe check --parse-only --mod-dir toi` catches brace and syntax errors across the mod in seconds.
   - `bin/ecosim_cli.exe run --scenario scenarios/world_1857_eng.txt --months 12 --out runs/<name>` (from `redux-eco-sim/`), then read `runs/<name>/report.md`. Any `load_error` means a file's math expressions read 0 in-game.
   - A/B test with `bin/ecosim_cli.exe compare runs/<baseline> runs/<name>` (also diffs self-op cost). For full-map stress testing: `python tools/make_stress_history.py`, then `--scenario scenarios/world_1857_stress.txt`.
   - Inspect live saves with `python redux-eco-sim/tools/read_save.py --country ENG` (or `--state <id>`, `--var ENG.gdp_amount`). **Check a save before believing a theory.** Compare against saves only on `world_1857_eng.txt` (Easy difficulty) made on current code.
3. **Generated PM data (never hand-edit):**
   - Generated files: `_economy_definitions_pms.txt`, `_economy_definitions_pm_assignments.txt`, `_economy_pm_modifier_factors.txt`, `01_economy_pm_modifiers.txt`, `economy_pms_l_english.yml`, `economy_pm_icons.gfx`, and the marked blocks in `eoanbr_tokens.txt` and `script_enums.txt`.
   - Source: `toi/documentation/Planning/EoaNBR Economy.xlsx` (read the xlsx directly, never pasted CSVs). Regenerate with `python toi/documentation/scripts/generate_pm_data.py` (stdlib only), verify with `python -B toi/documentation/scripts/verify_pm_audit.py`. Give balance changes as sheet values for Strat to enter.
4. **In-game `error.log` check:** search `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log` for `Errors occurred while reading math expression`. Each hit evaluates to 0, and the first error above it in the same file is the cause.

## Read before economy work
1. `toi/documentation/economy_overview.md`: what every system does, the monthly loop, what's on/off, design principles.
2. `toi/documentation/Planning/economy_rework/00_README.md`: active work plan (`M00`–`M18` in `milestones/`; M17 runs before M14), tools table, and rules learned the hard way. `EOANB_Redux_Economy_Redesign_Updated.md` is the target design; `decisions.md` holds Strat's answered design decisions (Q1–Q151, then dated sections); `ui_planning.md` holds the UI rework plan (U0–U5).
3. `toi/documentation/economy_docs.md` and `toi/common/scripted_effects/_economy_effects_documentation.txt`: the wrappers content is allowed to call.
4. `redux-eco-sim/CLAUDE.md` (if present) and `memory/` (local history—verify against current code).

## Economy file map (`toi/common/`)
| File | What's in it |
|---|---|
| `on_actions/_eoanbr_eco.txt` | Entry points: `on_startup` → `_reset`; `on_monthly_UCT` → `_advance_time`; `on_weekly_UCT` → `r_weekly_trade` |
| `scripted_effects/_economy_setup.txt` | `_reset`, `_init_country`, `_init_state`, `market_setup`, all global constants (`pops_global_var_setup`, `buildings_global_var_setup`, `resources_global_var_setup`, investment constants, `eco_debt_enabled`, `eco_cycle_enabled`) |
| `_economy_main.txt` | `_advance_time`, `_country_advance_time` (**the monthly order**), `create_econ_order_array`, `r_weekly_trade`, `on_monthly_industries`, `on_monthly_pops`, economic cycle, `ai_budget` |
| `_economy_main_rework.txt` | Pops pipeline (`pops_update`, `employment_update`, `get_pop_needs`, `pops_balance`, `bureaucracy_and_manpower_update`, monthly pop steps), `update_national_production_methods`, `national_debt_update`, `gdp_update`, `market_calc_gdp`, graphs |
| `_economy_industries.txt` | `industries_update`, `sectors_monthly` / `sectors_update` (M04), `industry_utilisation_calc` (railways follow their state's `railway_utilisation`; mirrored by the getter `get_industry_utilisation`), `industries_monthly`, PM/AM cache, `industry_production_update`, `manufacturing_base_update` / `manufacturing_contracts_monthly` (M08), `subsist_and_arable_update` (M05), `base_wage_*`, `add_rgo_internal` / prospecting (M06), construction/retooling |
| `_economy_market.txt` | `market_update`, `national_market_states_update`, `market_calculations` (target prices), `market_prices_monthly` (actual prices), `market_cache_update`, `calc_industrial_capacity` (Infrastructure Efficiency, `railway_utilisation`), `calc_shipping_capacity`, `calculate_military_demand`, `resource_cost@` (M08), `trade_update`, `trade_ai_calculation` |
| `_economy_budget.txt` | `budget_update` (`taxes_update`, `spending_update`, `net_budget_update`), M13 `budget_clamp` / controls, `spending_effects_update`, `change_manufacturing_split`, `sales_tax_goods_menu_update` |
| `_economy_investment.txt` | M09 investment: `investment_prepare`, `investment_state_opportunities`, `investment_monthly`, opportunity ROI, headroom (Q147), sector surplus payouts (Q150), investor confidence (`investment_confidence_calc`), private railways/ports (`investment_transport_benefit`) |
| `_economy_companies.txt` | M10, M15, M16 companies: holdings, `company_owner_mix_calc`, `company_bonus_calc`, `companies_monthly` / `companies_update`, `companies_cash_monthly` / `companies_fund_tier`, founding and names, liquidation/bailout, government actions (`company_nationalize`, `company_privatize`, `company_found_state_owned`, `company_set_grant`, `company_buy_stake`, `company_sell_stake`, `company_order_behavior`, `company_reorganize`), shares and value (`company_shares_split`, `company_valuation_update`, `companies_capital_monthly`), the stock exchange (`stock_market_monthly`, `stock_market_crash`), strategy (`company_strategy_monthly`, `company_behavior_update`), mergers (`companies_acquire_monthly`), `companies_totals_update` |
| `_economy_banking.txt` | M11–M12 banking & currency: `money_startup`, `currency_monthly`, `currency_flows_update`, `bank_monthly` / `bank_update` / `bank_close_monthly`, `bank_status`, `central_bank_monthly` (independent central banks), minting levels (`currency_minting_*`), upfront construction payments, pop credit reservations, defaults |
| `_economy_projects.txt` | Country projects (`proj_create`, `proj_update`, `proj_done`) |
| `0_eoanb_debt_effects.txt` | Debt-level checks (`debt_level > 49.9`, ~200% of annual GDP, fires bankruptcy) |
| `_economy_definitions_industries.txt` | Building/RGO definitions, base employees, outputs, tech unlocks, arable land use, `building_common_crop@` |
| `_economy_definitions_units.txt` | Goods demand from military units |
| `_economy_ui.txt` | Figures the Macro tab shows: `eco_ui_refresh_general` (General and the population side panel), `eco_ui_refresh_finance` (Finance), `eco_ui_refresh_loans` (its loans side panel), `eco_ui_finance_changed` (call after any Finance control), `eco_ui_refresh_stocks` (the stock market, on Finance and Companies), `eco_ui_refresh_sectors`, `eco_ui_refresh_companies` (Companies and its two side panels), `eco_ui_companies_changed` (call after any Companies control), `eco_ui_refresh_open_tab` (whichever is open; monthly and on opening) |
| `_economy_tests.txt` | `finance_tests` (console: `effect finance_tests = yes`) |
| `scripted_triggers/_economy_getter_functions.txt` | Trigger-safe getters (`get_pm_values`, `get_construction_cost`, cache readers, tooltip helpers `get_industry_figures` / `_input` / `_utilisation`) |
| `modifier_definitions/00_economy_modifiers.txt` | Economy modifiers (confidence, incentives, efficiencies, tax limits, sector factors) |
| `dynamic_modifiers/economy_dynamic_modifers.txt` | `resource_trade` (goods → HOI4 resources ×10 × `military_resource_share`), `budgetary_spending` |
| `ideas/_economy_tokens.txt`, `0_eoanb_state_country.txt`, `eoanb_economic_crisis_ideas.txt` | Tokens, economic-cycle ideas, debt-crisis ideas (`edc_bankrupt`) |
| `scripted_effects/_eoanbr_history_effects.txt` | `set_tech_*` tier effects (sets techs + default `base_wage` guarded by `has_variable`) |

History data:
- `toi/history/states/*.txt`: `<industry>_size`, `known_deposits@token:<rgo>`, `potential_deposits@token:<rgo>`, `deposit_quality@token:<rgo>`, optional `arable_land`, `land_quality`, `crop_eligible@token:<farm>`, `base_wage`. Blocks between `# >>> 1857 economy target` and `# <<<` are generated—don't hand-edit. HOI4 `resources` and factory blocks don't feed the economy (factories are offmap via Manufacturing Base).
- `toi/history/countries/*.txt`: country `base_wage` (set *before* `set_tech_*`), tech tier, budget, debt.

## The monthly tick (`_advance_time`, then `_country_advance_time` in rank order)
Currency market changes settle → `currency_monthly` (reserves, P, exchange rates, revaluations, GDP money shares) → per market leader: `market_prices_monthly` (step actual prices, copy to members/states, `market_cache_update`), `market_companies_update`, `stock_market_monthly` → per bank: `bank_monthly`. Per country: `national_debt_update` → `add_treasury` → `ai_budget` (AI) → `spending_effects_update` → `update_national_production_methods` → `r_update_modifiers_country_effects` → `bureaucracy_and_manpower_update` → `sectors_monthly` → `companies_monthly` → `investment_prepare` → **per controlled state:** `bank_construction_monthly` → `on_monthly_industries` → `on_monthly_pops` → `base_wage_update` → `industries_monthly` → `investment_state_opportunities` → `pops_balance` → `fix_negative_workforce` → `reload_industries_array` → `subsist_and_arable_update` → `employment_update` → `industries_update_construction_retooling` → `industries_update` → `pops_update` → **country:** `national_market_states_update` → `sectors_update` (calls `companies_update`) → `manufacturing_contracts_monthly` → `manufacturing_base_update` → `update_country_pop_stats` → `investment_monthly` → market leader (`calc_shipping_capacity`, `market_update`, `market_statistics_update`, `market_calc_gdp`) → `budget_update` → `national_debt_update` → statistics → `check_economic_cycle`. After all countries: `bank_close_monthly` → `currency_flows_update`.

One-tick lags are intentional (wages use last tick's labour utilisation; target utilisation uses last tick's sector margins; revenue uses start-of-tick prices from last month's supply/demand; investment opportunities use last month's accounts).

## Data model
- **Tokens** index everything (`token:food`, `var@token:food`, `var@var:t`). Static definitions live in `global.*`.
- **Units:** pops in thousands; money `1,000 = £1M`; every flow is per month. Legacy foreign government debt records (`debt_to_bank_k@`, `money_lent_k@`) use 1,000× normal money units and are creditor/borrower-real across exchange rates (do not assume numeric equality).
- **Temps don't belong to a scope:** a temp survives scope changes inside one effect execution and clears when that execution ends. Don't build `PREV.` plumbing for temps.
- **State-industries (M04, Q90):** states store only what calculations need (`size@`, PM/AM, construction/retooling, ownership, jobs/employment, `output@`, `input_scale@`, accounts, `dividends@`, trailing `margin@`, and pops' `pops_need@`). States keep no per-good figures.
- **Land & Deposits (M05–M06):** `arable_land`, `arable_land_available`, `land_quality`, `crop_eligible@`, `subsistence_capacity`; RGOs use `known_deposits@`, `potential_deposits@`, `deposit_quality@` (worked deposit = `size@ <= known_deposits@`). No economy code reads HOI4 state resources.
- **Sectors (M04):** country-level `sector_*@` accounts, `sector_utilisation@`, `sector_states@` (top 5 states), `sectors` / `methods_in_use`, and PM/AM market cache (`market_output_value@`, `method_input_cost@`, `method_construction_cost@`).
- **Manufacturing Base (M08):** `manufacturing_base`, `manufacturing_split@`, `offmap_factories@`, `manufacturing_contracted`, `manufacturing_contract_spending`. Military resources scale ×10 (`resource_cost@`), gated by `military_resource_share`.
- **Investment & Companies (M09–M10):** `sector_capital@`, `sector_construction_reserve@`, `sector_debt@`, `investment_fund`, `infrastructure_fund`, tiered `investment_states@` / `investment_industries@`; global company records (`global.company_*@<id>`, id 1–10000; 0 = generic owner, >10500 = government), plant ownership in `owner_companies@` / `owner_sizes@`.
- **Shares & Strategy (M15–M16):** `company_shares_*@` (thousands: `private`, of which `fund`, then `state`, `creditor`, `treasury`), `company_value@` (share price basis; `company_asset_value@` still decides debt limits and insolvency), `company_share_price@`, `company_behavior@` (1–5), `company_complacency@`, `company_research_level@`, `company_department@<id>^d`; market-leader `stock_*`. Laws act through `company_market_share_limit`, `company_reorganization_allowed` and `company_research_factor`.
- **Banking & Currency (M11–M12):** market-leader `base_money` (nominal), `price_level` (real erosion = old P / new P), `currency_reserves`, `exchange_rate`; country-level `bank_reserves`, `bank_capital`, `bank_loans`, `bank_credit_capacity`, `bank_credit_available`, `bank_interest_rate`, `bank_crisis`.
- **Prices:** `price@` (actual, monthly) and `target_price@` (weekly, trade AI) sit on market leader and copy to members/states (`controller:price@var:r`).
- **Pops (M02–M03):** 5 classes in `global.pops_array` (`slaves`, `peasants`, `working_class`, `middle_class`, `upper_class`), no pop savings, `pops_wealth@` (1–200), `pops_debt@`; soldiers sit in `active_manpower` outside classes.

## Script semantics & Strat's conventions
- `check_variable` has no `<=` or `>=`—use `<`, `>`, `=`, and `NOT`. Multiply/divide truncate; raw×raw wraps past ~922M.
- **Math expressions** (`set_variable = { x = { value = a ... } }`) are preferred for speed, with strict rules:
  - Guard every division (math expressions don't guard `/ 0`).
  - Stage `arr^i` into a temp before reading it inside a math expression.
  - **Never use math expressions in trigger blocks** (`scripted_triggers`, `scripted_gui` triggers, `scripted_localisation` triggers) or inside `modulo_variable` / `clamp_variable`.
  - `clamp` requires `min` before `max`: `clamp = { min = 0 max = 1 }`.
  - **Any load error earlier in a file zeroes every later math expression in that file.**
- `for_each_loop` clobbers temp `i` unless given `index = <name>`; don't name loop counters `i`.
- Test remainders that should be 0 against a small threshold (e.g. `0.001`), not `> 0`, because in-game population growth leaves raw 0.00001 remainders.
- `*_update` / `calculate_*` are **idempotent**; `*_monthly` advance state once per tick before `_update`.
- Document temp inputs/outputs in header comments. Content calls documented wrappers only. Don't stage single-use values into temps. Set targets directly instead of adding tracking tables.
- **Ask Strat before adding a new file to `toi/`**, debug and probe files included.
- Never revert, reformat, or tidy untouched files in a dirty working tree. Commit/push only when asked.

## Current status (2026-12)
- **Milestones completed in code:** `M00`–`M13`, `M15` and `M16` (gradual prices, pops/labour, wealth/demand, national sectors, land/subsistence, deposits/prospecting, infrastructure/shipping, Manufacturing Base, investment pools/headroom, companies slices/founding, banking/credit, money/currency, M13 government/budget/tax/law controls, M15 shares and stock exchanges, and M16 company strategy). See `toi/documentation/Planning/economy_rework/milestones/` for detailed verification notes and run baselines.
- **M15 and M16 (2026-12-22):** simulator-tested (`redux-eco-sim/tools/test_m15.py`, 17 cases) and previewed, not yet checked in-game. New sprites, so the game needs a full restart.
- **Next milestones:** `M17` (branches/influence) and `M18` (development fund), then `M14` (1857 startup balance, re-enabling debt & cycles). UI rework (`U0`–`U5`) follows `ui_planning.md`.
- **Active toggles & map state:** `global.eco_debt_enabled = 0` and `global.eco_cycle_enabled = 0` until M14. The map is stripped to subsistence except `# >>> rework test industries` blocks (ENG 5 states, USA 33 RGO states, BNA 19 states); leave map history alone until M14.
- **Protected names / WIP UI:** Strat's active economy UI is `economy_window_container` / `budget_container` (`economy_window`, `budget_window`); never rename or hide them. `m13_budget_container` holds temporary M13 controls until replaced. `infrastructure_budget_level` is intentionally distinct from HOI4's `infrastructure_level` getter—do not rename it.
- **Macro → General (2026-12-21):** rebuilt to Strat's approved mockup with a population side panel (`economy_class_container`), checked in-game. See `ui_planning.md` §5.1. `investment_confidence_modifier` now drives borrowing and saving (`investment_confidence_calc` in `_economy_investment.txt`: the general pool, sector capital and company treasuries), simulator-tested, not yet checked in-game.
- **Macro → Sectors (2026-12-22):** restyled to match General and Finance: same boxes, icons, category filters, stacked bars and tooltips, and no boxes inside boxes in its side panel (`economy_detail_container`). Same content as before. Simulator-tested and previewed, not yet checked in-game. See `ui_planning.md` §5.2.
- **Macro → Finance (2026-12-22):** rebuilt in the same style with a loans side panel (`economy_loans_container`), plus new mechanics: minting levels, Print Money / Suspend Gold / Devalue, buying gold, bank bailouts, five bank statuses, a self-steering independent central bank, and a stability penalty above 4% yearly inflation. Simulator-tested and previewed, not yet checked in-game. See `ui_planning.md` §5.3. The AI doesn't use the new controls yet.
- **Macro → Companies (2026-12-22):** new tab with a company side panel (`economy_company_container`) and a Found State Company one (`economy_found_container`), plus nationalizing, privatizing, state founding, single-company grants, closing down, a bankruptcy policy and more company names. Simulator-tested, and Strat approved its look in-game; the controls themselves aren't confirmed in-game yet. See `ui_planning.md` §5.4. Shares, the stock market, behaviors, complacency, research and departments came on with M15 and M16; foreign owners and branches are grayed until M17. The AI doesn't use the new controls yet.
- **2026-12-21 audit:** bug fixes, simple AI budget easing (`ai_budget`), privately built railways/ports and an optimisation pass are in code and simulator-tested, not yet checked in-game. A full budget/economy AI revisit is in the backlog. The market leader's duplicate of its market's military resources is intended.
- **Known deferred issues:** Market screen per-state lists are empty since M04 (Q89) until UI rework uses `sector_states@`; pops start slightly in debt during ticks 1–3 until M14 balancing (Q81); M13 in-game smoke test & debt-enabled AI solvency tuning remain open.
