# M18: Development fund

**Spec:** §13, §21. **Depends on:** M09, M13. **Questions:** Q51, Q122; [ui_planning.md](../ui_planning.md) UQ27 and UQ30, decided 2026-11-25; Strat's answers of 2026-12-23 below. **Status:** built 2026-12-23 and tested in the simulator, not yet checked in-game.

**Order:** before M14. Strat moved the development fund out of the budget's controls on 2026-11-25 (UQ27), so it isn't confused with industrial subsidies.

## Goal
Replace the development fund's budget level with programmes the player sets up on Macro → Sectors: a sum of money, spent over a number of months, toward an objective. It lets a player throw money at a sector to grow it. The model is Geoplanetical's projects.

## Before M18
- **The line:** `spending_update` sets `development_fund_spending` (from `development_programme_spending`, 0 under `eco_government_investment_disabled`), and counts it in `subsidies_spending`. `government_budget_commit` sets `development_fund_due` (M13), which `currency_monthly` revalues (M12), and `investment_monthly` adds it to `investment_fund_income`, so it all reaches the general pool.
- **The control:** `change_development_fund`, at most `global.government_investment_max` (5% of GDP). M13 replaced it with `development_level`, which charged every country about 1% of GDP a month at its default level.
- **Laws:** under free-market capitalism, M13 restricts targeted sector subsidies and direct development funding.
- **Investment order (M09–M11):** in each tier, companies fund their own industry first, then sector capital and the general pool, with bank credit behind them. Market headroom cuts expansions and new plants (Q147). Sector capital above its reserve is paid out as dividends (Q150).
- **Country projects** (`_economy_projects.txt`): Strat's own project system, with goods and a build speed. It may be worth reusing for a programme's record.

## Design (Strat, 2026-11-25)
1. **Programmes:** a programme has a sum, a number of months, and so a monthly payment. The budget's Development fund line is read-only: the sum of the active programmes' payments (UQ27).
2. **General programme:** its only objective is economic growth. Its payment goes into the general investment pool, as `development_fund_due` does now. The player can't choose how the pool spends it, so no layer is built on top of the pool.
3. **Sector programmes:** one or more sectors, with an objective: jobs, economic growth or onshoring. Each sector holds the programme's money in a pool of its own. It's spent on the sector's opportunities **after** all other investment that month, bank credit included. What it can't spend stays in the program's own pool, and goes back to the treasury when the program ends or is cancelled (Strat, 2026-12-23).
4. **Advice:** the programme screen recommends and warns according to the objective. At least: a warning when the sector has no opportunities, so the money will sit unspent.
5. **UI:** programmes are set up and cancelled on Macro → Sectors (UQ27), which also has a subsidy toggle per sector (UQ30). The budget's row is read-only.

## Build
1. The programme record and its monthly payment, committed with the other government transfers (`government_budget_commit`) and revalued with currency.
2. The general programme into `investment_fund`.
3. Sector programme pools, spent last in `investment_monthly`, with the rest kept until it's used or refunded.
4. The objectives' advice: scripted triggers and localisation for the warnings and recommendations.
5. The laws' restriction on sector programmes (M13's free-market rule).
6. The AI's use, if any.
7. **UI:** the Sectors programme block (ui_planning.md §5.2) and the budget's read-only row (§4.2). Retire `change_development_fund` and its M13 control.

## Answered (Strat, 2026-12-23)
1. **Unspent money** stays in the program's own pool, so it never becomes sector capital or gets paid out as dividends. It's refunded when the program ends or is cancelled.
2. **Market headroom:** programs obey it, but may build past it depending on the goal (jobs, for example).
3. **The goal** also sets the order opportunities are funded in, not just the advice.
4. **Opportunities:** all of them: expansions and new plants, PM/AM upgrades, and prospecting.
5. **Ownership** is the player's choice.
6. **Cancelling** refunds what isn't spent.
7. **Limit:** `global.government_investment_max` stays as the cap on all programs together.
8. **Interface,** modelled on Geoplanetical's "Prepare an investment" window: the sector, who it's for, the desired outcome and the budget. Then, stated plainly and without an adviser character: whether the plan makes sense, its risks, what will likely be built, how many jobs, and buttons for recommended changes (another goal, maybe another budget).

## Approved with the mockup (Strat, 2026-12-23)
Mockup: `Documents/EoaNBR icon drafts/macro_programs_mockup.png`, outside the repo. Strat's one change: every list scrolls.
- **Recipients:** private investors (the generic owner), the state, or one company in the sector. The state means a state company: one it already has in that sector, or else a new one founded with the first plant.
- **A program for a private company** is a free grant.
- **Building past headroom:** Jobs ignores it, Cut Imports may build as much as the country imports, Growth obeys it.
- **Jobs** skips upgrades that cut jobs.
- **Whole Economy** programs pay into the Investment Fund at once, so there's nothing to refund.
- **The AI** doesn't start programs until its revisit.

## Built (2026-12-23)
The mechanics are at the end of `_economy_investment.txt`, whose header there lists every variable.

| Part | Effects | How it works |
|---|---|---|
| Starting and ending | `program_start`, `program_end`, `program_remove` | A program is a record on the country: `programs` and `program_*@<id>`. It won't start above the cap or while a law forbids government investment. Ending it refunds the pool and any payment on its way |
| Paying | `programs_update`, `programs_commit` | `spending_update` counts the payments in `development_fund_spending`. `government_budget_commit` takes them, and they arrive with the next month's investment. Currency changes revalue what's in the pools |
| Spending | `programs_monthly`, `program_fund`, `program_fund_project` | After all private investment and the infrastructure fund, on what they left. The construction cost goes where that owner's bills are paid from: the sector's reserve, the company's treasury, or each owner of the plant by size for a private upgrade |
| The goal | `program_room_calc`, `program_opportunity_calc` | Jobs: most jobs for the money first, more so in states with many out of work. Growth: best return first. Cut Imports: most goods for the money first. New deposits come last, except under Growth |
| Too little money | `program_quote` | It saves for a plant of a decent size. The size it accepts falls each month it starts nothing (as Q126), and in its last month it takes what it can get |
| Finding places | `investment_prepare`, `programs_look` | A program's sector is always among those that look for a new state. When a player plans one, `programs_look` checks every other sector too, once a month. `investment_startup` finds the first opportunities at startup, for players only, so the windows aren't empty before the first tick |
| UI | `eco_ui_prog_*`, `eco_ui_refresh_program_new`, `eco_ui_refresh_program_run` | See [ui_planning.md](../ui_planning.md) §5.2 |

- A company builds only in states its country owns, and upgrades only plants it owns at least half of. A monopoly keeps other owners' plants out (M17).
- A program also ends, with its money back, when its company is gone or a new law forbids government investment.
- **The old automatic payment** (`development_level`) is gone for players, with its M13 buttons. The AI keeps it, and it goes into the general pool as before.

**Verification:** `redux-eco-sim/tools/test_m18.py`, 29 cases. In the 60-month run on `world_1857_eng.txt` (`runs/m18_final` against `runs/m18_base`), errors and warnings are unchanged and the cost is +0.1% ops. Britain's GDP ends 2.7% lower and its Investment Fund 55% lower, because the player no longer pays 1% of GDP into it automatically.

**In-game check 1 (2026-12-23):** both windows load with no math errors. Fixed after it: Can Build was 0 for everything until the first tick, the Imports header was cut off while sorted by, and the goal icons sat too low. The budget's Seigniorage and Public Enterprises lines, which had no figures, now show new coins and state companies' dividends, and Other Sources leaves them out.

**Defaults nobody has judged yet:** programs run 1, 2, 3 or 5 years, the budget moves in steps of 5% of a month's GDP, and out-of-work states count up to twice for Jobs.

**For M14:** on the stripped map a level costs 4,000–7,000 and Britain's 5% cap is about 300 a month, so the largest program buys about one level every year and a half. Either the cap or construction costs may need to move.

## Done when
- In the simulator, a general programme's payment reaches the general pool, and the budget line matches the payments.
- A sector programme funds that sector's opportunities only after other investment, keeps what it can't spend, and refunds it when it ends or is cancelled.
- The warnings show when a sector has no opportunities or no market headroom.
