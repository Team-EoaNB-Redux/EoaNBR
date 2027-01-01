# M14: Startup balance

**Spec:** all of it, as built. **Depends on:** everything before it. **Status:** built (2026-12-31), the whole world. The second and third stages and the Panic of 1857 wait for Strat's in-game check, the method values for the sheet, and the economic cycle for a decision.

## Goal
Rebuild the 1857 map on the finished systems, so world supply and demand start roughly in balance for every good. Then turn debt back on with real starting values. This is the old segment 03, moved to the end.

## Inputs
- [archive/03](../archive/03_startup_balance.md): the strip, the targets, the bankruptcy trace and how to measure.
- [pm_1857_tuning.md](../pm_1857_tuning.md): the 1857 PM values and wages already in the sheet.
- [eng_economy.md](../eng_economy.md) and [raj_economy.md](../raj_economy.md): scale and shape for the British Isles and India. They're a guide, not a rule. The targets are comments in the history files, written by `catalogue_1857_targets.py`.

## The Panic of 1857 and economic crises (2026-12-31, Q233-Q241)
- **The system** is one for every crisis (`economy_overview.md`, section 5; for content `Vision/world_systems_design.md`, section 10). The code is ECONOMIC CRISES in `_economy_banking.txt`.
- **The USA's weaknesses:** a mania of 60 for four months, a bubble of 65, banks with 0.2 months of GDP as capital, railways owing 40% of what they're worth and other companies 35% (its country history), and households owing 1 to 8 months of income in 11 northern states and Missouri (`starting_household_debt`). They cost it 1 to 3% of GDP by themselves.
- **The event** `eco_crash.1` gives a shock of 70 on 5 September 1857, between the September and October updates.
- **Result** (`runs/pan_b` against `runs/pan_n` without a panic, 60 months):

These figures are from before the rest of the world was built. The third stage has the new ones.

| | Severity | GDP at worst | GDP after 2 years | Unemployed at worst |
|---|---|---|---|---|
| USA | 69 | -10.7% (July 1858) | -5% | 9.6% |
| Britain | 20 | -3% (May 1858) | -1% | 7.1% |
| France | 18 | -3.4% (July 1858) | -1% | 3.7% |
| Prussia | 23 | -3.1% (July 1858) | -1% | 2.0% |

- **States:** incomes fall most in New York City and Long Island (-21%), Iowa, Illinois, Indiana and Wisconsin (-16 to -17%), and by 7 to 14% in the South, which loses far fewer jobs. Those were measured with a shock of 80.
- **Gone:** the ideas `Panic_of_1857_1` to `_4` and `USA_1857Panic0` to `5`, the events `usa_panic.1` to `.6` and `na_b_monthly_economic_panic_report`, and the monthly countdown decision.
- **Tests:** `test_crisis.py` (7 cases) and `test_m15.py`'s crash case.

## Fixes after the first playtests (2027-01-01)
What was wrong is at the end of `decisions.md`, how it works now in `economy_overview.md`. Runs `f0` and `f1` in `redux-eco-sim/runs` (60 months, without and with the Panic):
- **GDP** dips by 3 to 7% in the first year while the new map settles (12% in France, where prices fall the most), and is back where it started after one and a half to two and a half years. In the Panic the USA's real GDP falls by about 9%. Real growth after that is 2 to 6% a year, highest in Prussia and Austria, which may be too fast.
- **Money:** price levels end between 0.86 and 1.1. World production is within about 10% of need for most goods after five years.
- **The cycle** after five years: 203 countries in steady growth, 43 in fast growth, 28 in a boom, 37 in stagnation and 19 in a recession or worse. The Panic puts the USA in a recession, and about 85 countries feel it.
- **Factories:** the manufacturing base is 88 in China (441 before), 102 in Austria, 99 in Russia, 173 in Prussia, 240 in France and 410 in Britain.
- **To watch:** small exchanges (Piedmont, Denmark) can still have a share bubble and a deep crisis around 1860.

## Third stage (2026-12-31): the rest of the world
- **The map:** 1,019 states in 168 countries, from the documents in this folder and further research, replace the rough fill. 1,210 states have industries now and no `(rough)` block is left. Large and middling countries were planned state by state, small ones from what they were known for. Sub-Saharan Africa, Native Americans and islanders stay close to nothing except the large or advanced ones (Q209).
- **How it was solved:** each country got a target GDP and the industries it was known for. Food, wood and the rest were then sized so that each market makes what it needs, apart from what the country really bought or sold abroad. Railways follow what each state carries. The scripts are in `redux-eco-sim/runs/m14_plan` (see its `CLAUDE.md`).
- **Great cities:** the capitals and other crowded cities (Paris, Vienna, Berlin, Moscow, St Petersburg, Constantinople, Madrid, Warsaw, Trieste, Rio) keep about 30% of their workforce for urban centers, so their industries are limited to a share of the workforce and the rest went to other states of the same country. Each has a unit of farmland for every 500,000 people, or its homes would run out of land.
- **Forests:** 90 states without any had `forest_land` added, and 65 in Austria, Germany, the Danube, Italy, France, Japan, Switzerland and Belgium have more, because a level of logging needs 2 units.
- **Starting methods:** old `starting_pm@` and `starting_am@` lines further down the country files overrode the 1857 ones. 2,145 of them are gone from the planned countries and the rest from 26 finished ones. That gives Canada, Australia and New Zealand the steam engines and British farming the second stage meant for them, and costs most of them about 3% of GDP, because they buy more coal and machines. Britain and the USA had no lines that differed.
- **Factories:** the `# >>> 1857 factories` blocks are made again for the new industries. China (-37), Austria (-13) and Russia (-8) lose some, since their many hand trades would give them over one and a half times the old map's.
- **Stock exchanges:** German and Scandinavian shares doubled in the first months while companies' profits settled, which counted as a bubble and burst without any cause. In the first two years rising prices now only follow results (`stock_market_monthly`).
- **Result** (`runs/v1_60`, 60 months, debt on, no Panic, no techs researched). GDP a year, in the base currency:

| | At start | After 5 years | Estimate for 1857 | Budget after 5 years, share of revenue |
|---|---|---|---|---|
| Britain | £732M | £774M | £727M | +12% |
| USA | £771M | £871M | £812M | -3% |
| British India | £352M | £349M | £346M | +4% |
| China (Qing) | £844M | £814M | £765M | +2% |
| France | £541M | £553M | £600M | +10% |
| Austria | £316M | £352M | £320M | +9% |
| Russia | £297M | £288M | £375M | +5% |
| Prussia | £283M | £309M | £275M | +9% |
| Spain | £138M | £141M | £180M | -13% |
| Ottomans | £116M | £119M | £110M | -9% |
| Belgium | £100M | £127M | £85M | +5% |
| Japan (Shogunate) | £90M | £107M | £60M | +4% |
| Two Sicilies | £89M | £82M | £80M | -12% |
| Netherlands | £69M | £68M | £62M | +10% |
| Sardinia-Piedmont | £49M | £46M | £50M | -18% |
| Sweden | £43M | £50M | £43M | +7% |
| Brazil | £43M | £51M | £57M | +7% |
| Mexico | £38M | £39M | £57M | -70% |

- **Goods:** after five years the world makes up to 27% more of most goods than it needs, and a little too little coal (9%), entertainment (7%) and wood (2%). Average prices are 0.72 to 1.36 of base, except copper (0.65).
- **Jobs:** nowhere has over 5% unemployed after five years. Victoria starts with about 6%.
- **Eight years** (`runs/v1_b96`): still steady. The USA reaches £912M, Britain £804M and France £644M.
- **With the Panic** (`runs/v1_p`): the USA's GDP is 9.8% lower at worst (after eleven months, with 9.5% unemployed), Britain's 3.7%, Prussia's 3.6% and France's 3.9%. All are back within about 1% after five years.
- **Crises without the Panic:** the Papal States' and Luxembourg's shares in 1861 (70 and 46 of 100), San Marino's through Rome's, Utah's banks, and bad debts in Liechtenstein. An exchange with one or two companies can double in price within a year and then crash.
- **Companies:** 32 of the 329 are gone after five years, some of them bought by others. 10 of 37 railways lose money.
- **Economic cycle:** stays **off**, although Q225 wanted it on now. From the second year (`runs/t1_c`) it takes the first months' settling for a recession, and by 1860 the USA's GDP is 28% lower than without it. Turned on after four years (`runs/t2_c96`), it puts nearly every country in a boom at once. The boom ideas give +30 investor confidence, which feeds share bubbles, and almost every exchange crashes in 1861 and 1862 at the worst severity. It was made before the stock exchanges and the crisis system, which now make booms and busts from real causes. It needs a decision (`decisions.md`).
- **To watch:** Spain, Russia, Mexico, Brazil and Denmark stay below their estimates, and Japan, Belgium and the small German states above. Mexico, the Ottomans, Spain, Romania, Sardinia-Piedmont, Venezuela and Ecuador run deficits. Ecuador goes bankrupt in the sixth to eighth year. The money of several Indian princes, the Sepoys' included, falls to about half its value. Oldenburg, Perak, Johor, Kedah and the Date, Shonai, Tsu, Choshu and Tosa domains have no ports, because none of their states has a province the game counts as coastal.
- **Tests:** crisis, pops, homes, population, occupation, assimilation, migration, slavery, slave trade, States, Global, budget, M15, M17 and M18 pass. The migration, slavery and slave trade suites were rerun for the first time since M14. Some of their cases, and one each in the M17 and States suites, were changed because they assumed the stripped map: idle slaves everywhere, food above its base price, empty land in the South, no crowded homes. `eligible_exchange_weights` in `test_m12.py` passes again: its setup was older than the market's stored `market_can_trade`. Still failing, and already failing before this stage: `currency` and `retooling` in `test_m11.py`, `equilibrium_mint_deflation` and `law_coefficients` in `test_m12.py`, `marginal_and_assets`, `pp_upkeep` and `controls` in `test_m13.py`.

## Second stage (2026-12-31): the USA, India, other colonies, debt, money and companies
- **The map:** 1,027 states have industries. The USA follows the 1860 census scaled back to 1857, British India `raj_economy.md`'s state targets, and the other colonies researched estimates. South Australia has its copper (Burra and Moonta's field, quality 1.6). Misplaced mines elsewhere moved: Chile's and the Urals' copper up, Mexico's silver, France's and Cornwall's copper down.
- **Debt:** on. Britain owes £800M, others the pounds in their own comments. Interest starts lower (`default_interest_rate` 5, `loan_scarcity_rate` 2.5, a foreign premium of 1 + 2 per 100% of GDP), and what's paid at home goes to the upper class.
- **Money:** markets start with gold (`money_startup`), or with their history's `starting_gold_months`.
- **Investment:** sectors and the general pool start with four months of what they'd save (`global.investment_start_months`), so building doesn't stop and then surge.
- **Companies:** 329 from Van's documents, after merging state ones of the same type. Where nobody buys steel or machines yet, their ironworks hold iron mines and their workshops make tools. 18 new railways have grants of level 3 or 4 for the interest their governments guaranteed. First mergers are spread over years 2 to 12.
- **Transport:** gold and silver need a tenth of the transport other goods do. Railways follow what each state carries.
- **Land:** a full city's land is dear instead of at the minimum price (`subsist_and_arable_update`).
- **Settler colonies** use British farming, mining and steam methods, and their wages are a little lower.
- **Peru's guano** gives its government about £1.5M a year instead of £0.5M. The Hudson's Bay Company lost a factory that cost five times its GDP.
- **Result** (`runs/m14_final2`, 60 months, debt on, no techs researched):

| | GDP at start | after 5 years | Unemployed | Debt | Budget a year |
|---|---|---|---|---|---|
| Britain | £807M | £714M | 3.4% | 88% of GDP | +£10M |
| USA | £894M | £748M | 4.3% | 1% | even |
| British India | £346M | £332M | 0% | 12% | +£1M |

  With the princes and the rest of the subcontinent, India makes £542M at the start and £561M after five years. Unemployment peaks at about 7% in month 6 in Britain and the USA. Venezuela and Ecuador, which start owing more than a year's GDP, go bankrupt within five years, and nobody else does. 26 of the 329 companies are gone after five years, some of them bought by others.
- **To watch:** the USA ends below Q212's £820M, mostly from lower prices. Iron (0.4 to 0.55) and copper (0.25 to 0.45) are below half of base after five years in the big markets, because investors keep opening mines. About a third of the companies' railways lose money. Peru, the Netherlands, Colombia and Spain owe over their yearly GDP, and Spain, Mexico, the Ottomans and Colombia still run deficits. The USA imports most of its tools, since a tariff can't be set until the trade tab.
- **Tests:** population, homes, pops, Global, budget, M15, M17 and M18 pass. Some cases were changed because they assumed two companies, no debts or peasants in London. Still failing, and already failing before this stage: `currency` and `retooling` in `test_m11.py`, `equilibrium_mint_deflation`, `law_coefficients` and `eligible_exchange_weights` in `test_m12.py`, `marginal_and_assets`, `pp_upkeep` and `controls` in `test_m13.py`, `population_change` in `test_states_tab.py`. The migration, slavery and occupation suites haven't been rerun.

## First stage (2026-12-31): the rough world and the UK
- **The map:** 1,015 states have industries, in one `# >>> 1857 economy` block each. `(done)` is a state built from research (Britain's), `(rough)` a stand-in from population and tech. `redux-eco-sim/tools/map_history.py` reads the blocks into `tools/map_1857.csv` and writes them back. The history files are the source of truth.
- **Methods:** 54 methods have new outputs or inputs, 234 numbers in all. They're in `PENDING` in `generate_pm_data.py` until Strat enters `redux-eco-sim/tools/m14_sheet_values.csv` in the sheet. Livestock isn't in the sheet, so its values are in `pm_legacy_data.json` and `OUTPUT_AMOUNTS`. Methods from after 1857 got their family's factor and haven't been simulated.
- **Needs:** people spend less of their income on wood, coal, consumer goods and entertainment and more on textiles and services, and the better off now buy valuables. A level of logging needs 2 units of forest instead of 6.
- **Startup:** prices start at base, two settling rounds, sectors started at 90% use (100% since the second stage).
- **Factories:** `# >>> 1857 factories` blocks in the countries that would fall well short of the old map.
- **Result** (`runs/m14_toi60`, 60 months, debt off): Britain's GDP is £789M a year at the end, the USA's £737M, India's £301M. Most prices are 0.5 to 1.5 times base in the big markets, with iron and machinery the lowest (about 0.4 to 0.6). Unemployment in both is about 3%.
- **Tests:** the pops, homes, population, States, Global, budget, M15 and M18 suites pass on the new map, after some cases were moved to states that still suit them. Seven older cases (three in `test_m13.py`, three in `test_m12.py`, `invests_abroad` in `test_m17.py`) failed before M14 too: later changes outdated them. The migration, slavery and occupation suites haven't been rerun.
- **To watch:** Britain's general investment pool has £111M unspent after five years, because a balanced market leaves little room to build, and its GDP grows only about 1% a year.
- **Known gaps:** the USA and India are below Q212's targets until their own stages. Canada has no factories. Small, closed markets (Japan, Mexico) have goods at both price limits.

## Build
1. Remove the M00 test industries and turn the debt switch back on.
2. Rebuild each sector across the map, checking each good's world supply against demand.
3. **Land data:** set arable land, land quality and crop eligibility in state history wherever possible. The population fallback (Q24) stays only for states nobody has set.
4. **Deposits:** potential, known and quality per state (M06), with `set_variable = { <rgo>_size = N }` for the worked part. Sources:
   - the old map's values, commented out in each state's `resources` block (wood, coal, iron, chemicals, copper, fiber and food had the most);
   - the state lists in `_eoanbsys_state_resources_scripted_triggers.txt` (`has_coal_desposits`, `has_oil`, `has_aluminum`, `has_tungsten`, `has_chromium`, `has_titanium`, `has_rare_earth_deposits`), which startup used for random potential until M06 (Q100);
   - `_economy_states_setup_rework.txt`, deleted in M06 (Q101) and still in commit `9612e4cfb`: arable land, deposits and a soil quality for 108 US states.
   - The dated discoveries in `_eoanbsys_resource_deposits.txt` and other content add worked deposits through `add_x_deposit` since M06 (Q96), at the old HOI4 amounts. Check their sizes against the rebuilt map, and decide which should be known deposits for investors instead.
   - The sheet's RGO rows for the 15 manufactured goods are unused since M06 (Q97) and can go.
5. **Debt:** bring back the real starting debts. ENG's `starting_debt = 1500` is commented out in `ENG - Britain.txt`.
6. **Wages:** base wages for every tag. The largest countries have their own (2026-12-31), the rest use the `set_tech_*` seeds, which were lowered to 1850s levels then.
7. **Money, banks and companies:** starting base money, reserves, bank stocks and companies.
8. **Infrastructure (M07):** size railways and ports to transport demand (on the stripped map railways are paid the floor rate), and decide which techs, laws or content grant `base_infrastructure_cap_modifier` and `base_infrastructure_cap_factor`. Until something does, a road tech adds nothing in a state at its cap, which since 2026-12-25 is 10 plus 9 for each level of infrastructure (Q103). Check the shipping price's floor and cap (0.25–2, Q104).
9. **Manufacturing Base (M08):** on the stripped map no country gets a factory from its industry, so rebuilt manufacturing has to give each country a sensible factory count at the 10% default share. The 1857 factory counts are commented out in the state files (275 lines) as a guide. Check the contract cost (20 a factory since 2026-12-31), the laws' contracted shares (5–50%, Q114) and the split (20/50/30), the ramp's rates (10% of the gap a month, dockyards 4%, cuts 25%, Q115), the mobilisation shares (Q109), and the content bonuses (+10 base a factory, Q111). A fully mobilised country pays its contracts from the budget: check what Total Mobilization's 50% costs against GDP. Content that reads on-map factories (state-scope level checks, `free_building_slots`) needs converting or deleting. Rerun `import_save_inputs.py` on a save made after M08, so the simulator's military resource use is at the new equipment costs.

10. **Budgets:** revisit the balance of 2026-12-31 during this milestone and again after it (Strat). It was set against 1850s history at real GDP per head, which the stripped map doesn't have. Check most of all the European countries with large standing armies (Denmark, Sweden, Piedmont, Bavaria), Britain's navy, officials' pay, and flat amounts that don't scale with GDP: Russia's vodka money, Liechtenstein's £90K a month and New South Wales' £120K. Starting budget levels are in each country's history file.

## Done when
The bar is the one from archive/03:
- `world_1857_eng` stays stable for 60 months;
- startup GDP is near target;
- most goods sit between 0.5× and 2× base.
