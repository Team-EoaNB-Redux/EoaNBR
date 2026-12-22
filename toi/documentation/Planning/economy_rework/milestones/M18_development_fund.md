# M18: Development fund

**Spec:** §13, §21. **Depends on:** M09, M13. **Questions:** Q51, Q122; [ui_planning.md](../ui_planning.md) UQ27 and UQ30, decided 2026-11-25; the open ones below. **Status:** not started.

**Order:** not placed yet. Strat moved the development fund out of the budget's controls on 2026-11-25 (UQ27), so it isn't confused with industrial subsidies.

## Goal
Replace the development fund's budget level with programmes the player sets up on Macro → Sectors: a sum of money, spent over a number of months, toward an objective. It lets a player throw money at a sector to grow it. The model is Geoplanetical's projects.

## Exists now
- **The line:** `spending_update` sets `development_fund_spending` (from `development_programme_spending`, 0 under `eco_government_investment_disabled`), and counts it in `subsidies_spending`. `government_budget_commit` sets `development_fund_due` (M13), which `currency_monthly` revalues (M12), and `investment_monthly` adds it to `investment_fund_income`, so it all reaches the general pool.
- **The control:** `change_development_fund`, at most `global.government_investment_max` (5% of GDP). It's 0 for everyone, the AI included (Q122).
- **Laws:** under free-market capitalism, M13 restricts targeted sector subsidies and direct development funding.
- **Investment order (M09–M11):** in each tier, companies fund their own industry first, then sector capital and the general pool, with bank credit behind them. Market headroom cuts expansions and new plants (Q147). Sector capital above its reserve is paid out as dividends (Q150).
- **Country projects** (`_economy_projects.txt`): Strat's own project system, with goods and a build speed. It may be worth reusing for a programme's record.

## Design (Strat, 2026-11-25)
1. **Programmes:** a programme has a sum, a number of months, and so a monthly payment. The budget's Development fund line is read-only: the sum of the active programmes' payments (UQ27).
2. **General programme:** its only objective is economic growth. Its payment goes into the general investment pool, as `development_fund_due` does now. The player can't choose how the pool spends it, so no layer is built on top of the pool.
3. **Sector programmes:** one or more sectors, with an objective: jobs, economic growth or onshoring. Each sector holds the programme's money in a pool of its own. It's spent on the sector's opportunities **after** all other investment that month, bank credit included. What it can't spend goes into the sector's capital (`sector_capital@`).
4. **Advice:** the programme screen recommends and warns according to the objective. At least: a warning when the sector has no opportunities, so the money will go into its capital.
5. **UI:** programmes are set up and cancelled on Macro → Sectors (UQ27), which also has a subsidy toggle per sector (UQ30). The budget's row is read-only.

## Build
1. The programme record and its monthly payment, committed with the other government transfers (`government_budget_commit`) and revalued with currency.
2. The general programme into `investment_fund`.
3. Sector programme pools, spent last in `investment_monthly`, with the rest into sector capital.
4. The objectives' advice: scripted triggers and localisation for the warnings and recommendations.
5. The laws' restriction on sector programmes (M13's free-market rule).
6. The AI's use, if any.
7. **UI:** the Sectors programme block (ui_planning.md §5.2) and the budget's read-only row (§4.2). Retire `change_development_fund` and its M13 control.

## Open questions (raise with Strat before starting)
- **Surplus payout:** money dumped into sector capital above the sector's reserve is paid out as dividends the next month (Q150). Funding a sector with no opportunities would then mostly pay its owners. Should programme money be exempt (kept in the sector's programme pool or construction reserve until it's used), or is that acceptable?
- **Market headroom:** does programme money obey the headroom cut (Q147), or may it build past it, for example under the jobs objective? Either way the screen warns.
- **What the objective does:** only the advice, or also the order the sector's opportunities are funded in (jobs: most jobs per pound; growth: ROI; onshoring: output of goods the country imports)?
- **Which opportunities:** expansions and new plants; and PM/AM upgrades (an automation method cuts jobs, against the jobs objective) and prospecting?
- **Ownership:** does what it builds go to the generic owner, as a government grant does (Q37), or is it state-owned, paying the State enterprises revenue line?
- **Cancelling:** what happens to money already paid in but not spent?
- **Limits:** does `global.government_investment_max` stay as the cap on all programmes together?
- **The model:** what to take from Geoplanetical's projects.

## Done when
- In the simulator, a general programme's payment reaches the general pool, and the budget line matches the payments.
- A sector programme funds that sector's opportunities only after other investment, and puts what it can't spend where the answers above say.
- The warnings show when a sector has no opportunities or no market headroom.
