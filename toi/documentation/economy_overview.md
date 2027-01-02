# EoaNBR Economy: How It Works

A plain-English briefing for an AI assistant (ChatGPT, Claude or similar) that can't see the code. It explains what the economy simulates, how the parts affect each other, what is switched on, and what limits any new idea has to live within. It describes behaviour, not syntax.

Last checked against the code: 2026-12-28 for ownership, occupied states, Tribal pops, education, qualifications and the Budget tab, 2026-12-21 for the audit fixes (budget AI, transport investment, prospecting, maintenance), otherwise 2026-11-18 (M13 implemented and simulator-tested; M13 in-game validation and universal AI solvency remain outstanding).

## How to use this briefing

- You're helping design the economy of a Hearts of Iron IV mod. The person prompting you is usually Strat, the economy lead, who writes the script. Strat wants design thinking: mechanisms, trade-offs, failure modes, tuning levers. Don't write code unless asked.
- Each system below is marked **[LIVE]**, **[PARTIAL]**, **[OFF]** or **[PLANNED]**. Don't assume a system affects play because it's described here.
- Before you propose anything, read sections 9 to 11 (design principles, scripting limits, how to pitch). Most ideas that sound good fail one of those.
- Numbers given here are rough anchors for scale. Exact values live in a spreadsheet and change often.

## 1. What the game is

End of a New Beginning Redux (EoaNBR) is a total-conversion mod for Hearts of Iron IV (HOI4). It starts in 1857 and can run to the modern day. HOI4's own economy is little more than civilian and military factories, so the mod builds a full economic simulation in HOI4's scripting language: pops, industries, goods, prices, wages, trade, budgets, debt and investment. The spirit is close to Victoria, but it is much simpler inside, because HOI4 script is slow and every stored number makes save games bigger. Saves already take 5 to 10 minutes to load.

The economy ticks once a month for every country. Trade ticks weekly. Players act on it through a budget screen (five tax and spending adjustments per line), trade settings, building and upgrading industries, laws and national ideas, and events and focus trees. Content reaches the economy through modifiers and a set of documented effects such as "add treasury", "add debt", "add industries" and "construct industries".

## 2. The whole system in one paragraph

Every state has a population split into six classes, and a set of industries. Industries hire pops, turn input goods into output goods with a production method, sell the output at the market price, pay wages, and pass profit to their owners. Pops spend toward a target set by their income and consumer confidence, on a basket of goods that grows with their wealth. They hold no savings, and the classes that can borrow run into debt when they overspend. All production and consumption in a country and its subjects is pooled into one market, with one price per good, and each price moves with the ratio of demand to supply. Markets trade with each other weekly through a global market. Governments tax income, spending, dividends and trade, and spend on administration, the military, research, construction and subsidies. Deficits become debt, and too much debt ends in bankruptcy. Each state's wage floats with how tight its labour market is. The growth engine is investment (M09): retained profit and pops' investment build and upgrade industries where they pay best, and grow the sectors that are working near capacity.

## 3. The building blocks

### States and countries [LIVE]
- **States** hold everything physical: population, industries, arable land, resource deposits, infrastructure and the local wage.
- **Countries** hold technology, laws, modifiers, the budget, the treasury and debt. A country runs the economy of the states it *owns*.
- **Occupied states** (owned by one country, controlled by an enemy: `occupied`, `state_occupied_update`) stay in their owner's economy, cut off (Q155). They work at about half their output (`global.occupied_output`), pay no taxes, send no soldiers, have no bureaucrats and build nothing. The occupier gets nothing for now. A state controlled by an ally, or in peacetime, isn't occupied.
- Every country takes part, tribal ones too (since 2026-12-30). Only AFR and UCT never do (`is_non_player_tag`): AFR is the optional tag that merges African countries to save time, and UCT can't be played.
- **Closed Economies** alone in their market, as most tribal countries are, can't trade, so the weekly trade tick skips them (`market_stays_home`). Their prices still move every month. A player's market is never skipped.
- Countries are processed in rank order (the score ranking, not industrial power), highest first. That matters wherever there is a shared pool or first pick, such as investment.

### Pops [LIVE]
Population comes from HOI4's state population, counted in thousands. A fixed 35% of everyone is workforce; the rest are dependants. Each class in each state tracks its workforce, employment, earnings, spending, debt, wealth and consumer confidence. Unemployment is a class's workforce minus its employed, not a separate pop.

| Class | Role | Pay relative to the state's base wage |
|---|---|---|
| Tribal | Take no part in the economy | — |
| Slaves | Fill working-class jobs before free workers, for food and clothes. No income | — |
| Peasants | Subsistence farmers | Share of subsistence output |
| Working class | Manual and industrial jobs (the sheet's Wrk share) | 2× |
| Middle class | Skilled and professional jobs (the sheet's Mid share), and bureaucratic jobs | 4× |
| Upper class | Owns every industry and lives on dividends, peasants' rent and the rent on private homes. Also fills senior government jobs in the capital | 10× for those jobs only |

- **Owners' numbers follow what they own:** each industry holds owner places for the upper class, about 2% of its jobs.
- **Slaves** exist only where history sets a starting share (`slave_share` in the state files: the US slave states, Indian Territory, Brazil, Cuba, Puerto Rico, Suriname, Curaçao and Paraguay). The slave trade enslaves more people and moves them. See "Slavery" below.
- **Tribal pops** (Q154) are in stasis: no income, no needs, no taxes, no jobs, no draft, no offices, no schooling. They grow with the population. They start from `tribal_share` in the state files, a share of the state's people. Each month a few settle as peasants, if there's free farmland: 0.06% a month (`global.tribal_settle_rate`), up to four times that with the government's full reach (administrative capacity × infrastructure and railways), and more with technology and literate peasants. Where the land is overcrowded and that reach is under 10%, a few peasants go Tribal (`tribal_settle_calc`, `pops_tribal_monthly`). They leave the farmland to the peasants, and don't count in unemployment.
- **Bureaucratic jobs** come from population: 1.5 per 1,000 people in core states, half that elsewhere, plus 5% more in the capital for the upper class. The government pays them. They compete with private jobs for the middle class, and administrative capacity is the share filled.
- **Active manpower:** HOI4's fielded and training manpower is taken out of the peasants and the working class, by state population, and returned when soldiers demobilise. Their pay and upkeep stay on the military budget lines.
- **Qualifications** limit moves up into the middle and upper classes. Each class has its own in each state (see "Pops changing class").
- **Education:** see its own section below.

### Slavery [LIVE]
Design and answers: `decisions.md`, Q199–Q208. Code: `slavery_allowed_calc`, `pops_slaves_monthly`, `slaves_free`, `pops_slaves_upkeep` and `employment_update` in `_economy_main_rework.txt`, `slaves_births_deaths` in `_economy_main.txt`, `industry_slaves_calc` and `subsist_and_arable_update` in `_economy_industries.txt`.

- **Where:** not where the owner bans it, not in the owner's core states under Colonial Slavery, and never in a **Free State** (`free_state = 1` on the state, for example the American North).
- **Work:** half of all slaves work, against 35% of free people. Farms and mines (every RGO) get them first, then other industries. The rest work idle farmland before peasants get it (`slaves_on_land`).
- **Cost:** employers pay for food and clothes (`slaves_upkeep`, the basket of wealth level 5), a tenth to a quarter of a wage. It counts as demand for goods and pays sales tax. On idle land slaves grow most of it, and what they make beyond it goes to the upper class (`slaves_land_profit`).
- **Machines:** investors price labour at what it costs in that state, so saving it is worth little where slaves work.
- **Births and deaths** are their own. Luxury plantations and most mines kill far more of them (`slaves_hard_labor`).
- **Freedom:** a ban frees everyone the next month. Gradual Emancipation frees 6% of those left plus 2% of the original number a year, and children are born free. Freed people become peasants while there's farmland, then working class, and fewer of them work.
- **Free workers:** many slaves mean little bargaining power (see "Wages").
- **The slave trade** (`slave_trade_monthly`, every three months on a country's migration turn) follows what slaves are worth to a buyer, not migration's pull:
  - **Worth:** 48 months of the wage a slave saves, less upkeep. States want them where farms and mines are short of hands, where plantations hire workers, and where land is idle and the state is empty.
  - **Within a country:** states where they're worth less sell to those where they're worth more, except under Gradual Emancipation or a ban.
  - **Between countries:** only under Slave Trade (the modifier `slave_trade_allowed`).
  - **New slaves:** under Slave Trade, and outside core states under Colonial Slavery (`enslavement_allowed`). Tribal pops and free people of Marginalized cultures are enslaved, more at a higher price, under Peonage and in wars. It adds hardship there.
  - **Overseas** there's one price (`global.slave_price`, `slave_world_update`), which moves with what buyers want and sellers can send. Some die on the way. A seller saves up its share and then sends all it can (`slave_shipment`), so buyers get people of a few cultures and not of a hundred.
  - **Money:** buyers pay from the investment pool. It becomes dividends where the slaves came from (`slave_income`), less the government's tenth (`slave_trade_duty`).
  - **Culture:** they keep theirs, which counts as Marginalized, and slowly take on that of the slaves born there (`slave_cultures_yearly`).
- **Resistance** (`slave_resistance`, 0 to 1 in each state, `slave_resistance_monthly`):
  - **It grows** with the enslaved share of the people, hard labor, being bought and sold, hardship, a free state next door, wars and occupation. Public Order Policy holds it down.
  - **Slower work:** up to 25% less from the same inputs (`slaves_work`).
  - **Escapes** to a free state next door, in this country or another (`slave_escapes`).
  - **Revolts** from 0.5 on (`slave_revolt_look`, event economy.215). They stop work, kill, and fade within half a year. The government can send troops, leave it to the owners, or free the slaves there.
- **Everyone else in a slave state:** peasants and the working class learn more slowly, and fewer migrants come. Slaveholders' profits give them influence (`slave_power`), which nothing reads until the politics rework.
- **Patrols against it** (`slave_patrol_update`, the Slave Trade decisions):
  - A country that bans slavery and has the ships can patrol at three levels. Patrols free some of those shipped between countries and make the others cost more. Britain starts with them, and its freed people settle in Sierra Leone.
  - It can demand that a country ends its trade. One that signs gets a treaty (the modifier `slave_trade_banned`), and keeps its slaves and its sales at home. One that refuses can have its ships searched for five years.
  - Their cost is part of the Budget's Other Spending.

### Goods [LIVE]
There are 32 goods. Raw goods are food, luxuries, wood, fiber, iron, coal, copper, valuables, oil, rubber, aluminum, tungsten, chromium, titanium, silicon and rare earths. Made goods are steel, tools, machinery, chemicals, plastics, composites, electronics, portable power, consumer goods, textiles, vehicles, appliances, computers, electricity, services and entertainment.

- Each good has a fixed base price, for example food 2, wood 2, coal 2, iron 3, textiles 4, consumer goods 5, steel 8, machinery 20, valuables 25.
- Goods are also HOI4's strategic resources. The economy tells HOI4 how much of each good a country has, so military factories making equipment draw on the same steel and iron, and military use counts as market demand.
- Transport and shipping capacity are services, not tradeable goods (see Infrastructure Efficiency).

### Industries [LIVE]
An industry is one building type in one state, with a **size** (a number of levels). Kinds:
- **Resource extraction (RGOs):** mining, forestry and some gathered farm goods: wood, coal, iron, copper, valuables, oil, rubber, aluminum, tungsten, chromium, titanium, silicon, rare earths, chemicals (nitrates, guano, sulphur), food, fiber and luxuries. Size is the part of the state's known deposit that is being worked. Manufactured goods have only factories (M06).
- **Farms and plantations:** crop farms, rice paddies, livestock ranches, and cotton, luxuries and rubber plantations. They use arable land, need their crop to grow in the state, and yield in proportion to its land quality.
- **Factories:** steel foundry, mechanical works, tooling workshop, textile mill, consumer goods factory, chemical plant, and later electronics, vehicles, computers, synthetic fuels and more.
- **Urban:** urban centre (services), power plant, entertainment hub.
- **Transport:** railways and ports. They make transport capacity, not goods.
- **Subsistence farms:** automatic. They fill all arable land nobody else uses and are worked by peasants.
- HOI4's civilian factories, military factories and dockyards **aren't industries** since M08: they're offmap, and follow the Manufacturing Base (section 5).

Industries unlock with technology, and so do oil, aluminium, tungsten, chromium, titanium, silicon and rare earth deposits. Every industry runs one production method and one automation method.

### Production methods (PMs) and automation methods (AMs) [LIVE]
- A **PM** is a recipe. Per thousand base workers it sets how much the industry makes, which inputs it needs, how the jobs split between the working and middle classes, how much transport it uses, and what it costs to build and how long that takes. PMs come in four eras: 1857, 1900, 1950 and 2000.
- An **AM** is a second layer on top: steam engines, electrification, assembly lines, robots and so on. AMs mainly cut labour and add inputs such as machinery.
- Technology unlocks PMs and AMs. New buildings start on the latest unlocked method. Existing buildings only change method by retooling, which costs goods and time. Investment retools them when the newer method pays (M09).
- Every PM number is generated from Strat's "EoaNBR Economy" spreadsheet by a script. The sheet is where balancing happens.
- Technology bonuses go on individual PMs and AMs (`pm_x_throughput_modifier`, `pm_x_employment_modifier`), with few exceptions. The employment one scales the workers left once the AM has made its cut, so −10% always means 10% fewer workers for the same output (an AM that cuts 60% then cuts 64%). A plant's PM and AM modifiers add up.

### The technology trees [LIVE]
- Eight tabs hold 764 economy techs from 1500 to 2060: agriculture, extraction, industry, transport, electronics, science, socio-economics, and humanities.
- Each tab's rows fit the institution frames drawn behind it, so a tech sits in the institution it belongs to.
- A tech has one parent and never merges two lines. Whatever else it needs is a dependency.
- **Laws:** 248 laws need a tech (`global.tech_unlock@token:law_x`), and the other laws are open from the start. The law list grays out what a country can't pick yet and names the tech. The trigger `law_is_unlocked` answers it for scripts. Tribes (chiefdoms) always have Restorative.
- **Household needs:** oil waits for Oil Refining, electricity for Transformer and vehicles for Gasoline Automobile.
- **Start:** each starting tier has every economy tech up to its year (`_eoanbr_history_effects.txt`), except tribes and early kingdoms, which have a handful.

### Land and resources [LIVE]
- **Arable land** (M05): each state has some, set in history. Where history doesn't set it, it falls back to the workforce / 15 + 1 until every state's history does. Commercial farms take it up, and whatever is left becomes subsistence farming.
- **Land quality** (M05): a number per state, 1 unless history sets it. It scales the land's carrying capacity and the output of every commercial farm in the state.
- **Crop eligibility** (M05): one yes or no per farm per state (`crop_eligible@<farm>`). Crop farms and livestock ranches grow everywhere unless history forbids them. Rice paddies and the cotton, luxuries and rubber plantations grow only where history allows them. Farms can't be built where their crop doesn't grow. No history sets eligibility or land quality yet, so the uncommon crops can't be built anywhere.
- **Subsistence** (M05): the land left has a **carrying capacity** = land × land quality × subsistence yield technology × 10 thousand peasants per unit. Peasants up to it make the full yield, and those past it farm marginal land at half the yield, so nobody is stranded without work. Technology raises the capacity, never the yield, while ideas and laws (`subsistence_farm_output_factor`) scale the yield. Infrastructure doesn't matter. Landowners take a share of the output as rent, set by the Property Law (`peasant_rent_share`: 30% under Arbitrary Enforcement, 15% under Customary Tenure, 20% under Property Rights, 5% under Cooperative Ownership). Under State Ownership and Leasing, most of it goes to the state (`state_land_rent_share`). Commercial farms pay no rent.
- **Land's price** (Q171): each state has a price for a unit of farmland (`land_price`), 20 years of the usual rent on it. Crowded land and good harvests make it dear, and so do cities taking up more of it. In a city with no farmers left, land is worth a full farm's rent times the share of the land that homes take up, so London's is the dearest in Britain. New homes and new farms pay it to the land's owner, and the land tax is charged on it.
- **What else takes land** (Q168): homes, and a little for each level of any factory, mine, railway or port (`global.industry_land_use`).
- **State land** (Q175) is farmland nobody works (`state_land`). The government can sell a tenth of a state's farmland at a time to the country's investors (`state_land_sell`), and Tribal pops settle sold land faster.
- **Forests** (Q169, Q170): `forest_land`, in units of farmland, comes from the state history. Logging can't outgrow its forest: every 2 units support a level, so forest takes the place of wood deposits. A forest is cut down, kept or regrown (`forest_policy_now`). Left alone, people clear while farmland is full and wood isn't cheap, and regrow while wood is dear and land lies idle. Clearing turns 0.25% of a forest a month into farmland and supports half as much logging again while it lasts. Environmental Protection laws slow clearing or forbid it. The player can set a state's policy (`state_forest_policy_set`).
- **Deposits** (M06) are state data, set in history per good: *potential* (`potential_deposits@`, not found yet), *known* (`known_deposits@`, found, worked or not) and *worked*, which is the RGO's size. Wood's known deposit is its forest. An RGO can't be bigger than its known deposit, and building one opens up known deposits nobody works yet. Nothing depletes. **Deposit quality** (`deposit_quality@`, 1 unless history sets it) scales the RGO's output from the same inputs and workers, so an RGO makes size × utilisation × its methods' productivity × quality × the infrastructure effect. HOI4's state resources play no part: the army gets its goods from the economy through `resource_trade`.
- **Prospecting** (M06) finds only what history put there. The search button on Economy → States starts a government-paid search, whose whole cost is charged up front (cancelling refunds it), and it resolves the next month: a normal find moves 10–30% of the remaining potential into known deposits (times prospecting ability), and a major find, rarer as more of the deposit is found, moves 50–100% and tells the player. Investors prospect too from M09. Both the government and investors can look for more while known deposits are left (since 2027-01-01). Investors do once what's known is less than 1.5 times what's worked and being built.

### Markets and prices [LIVE]
- Every independent country leads its own market. Subjects join their overlord's market, and other countries can be placed in another's market, like a customs union.
- There is **one price per good per market.** Production and consumption from every state of every member are pooled.
- **Target price:** base price × (demand ÷ supply)², held between a quarter of base and four times base. A 10% shortage raises it about 21%, and a large shortage pins it at 4×. Valuables use the same supply/demand pricing as other goods (M12).
- **The actual price moves toward the target gradually,** once a month at the start of the tick, before anyone is paid. Each month it closes a share of the gap: 30% for a small gap, 20 points more for every 100% of gap, and at most 70%. A gap under 2% doesn't move it. The gap counts a doubling and a halving the same. A 4× shortage therefore lifts the price about 3.1× in its first month. An ordinary 10% gap halves in about two months and is inside the dead band after five. The four values are globals in `resources_global_var_setup`. At startup, and for a new country, prices start at their targets.
- Revenue, wages, pop spending, GDP, trade income and tariffs all use the actual price. The trade AI uses the target (see Trade).
- Supply is production plus imports. Demand is pops' needs, industry inputs, materials for construction and retooling, military demand (unit upkeep, and a tenth of a good for each resource military production uses, M08), and exports.
- The target is recomputed weekly as trade changes, and monthly as production and consumption change.

### Trade [LIVE]
- Each market sets a route per good: an amount to import or export, run weekly.
- All markets together form a **global market** with a world price per good, priced by the same rule over world supply and demand. Each market leader sees the world without the countries it can't trade with. The world price also has a weekly target and an actual price that moves monthly, by the same curve.
- Imports add to a market's supply and exports add to its demand, which pulls local prices toward world prices.
- Trade is limited by partners (you can't import more than others offer) and by shipping capacity from ports and convoys. If shipping is overloaded, all trade scales down.
- **The shipping price** follows use (M07): it's the market's shipping usage (use over capacity), between 0.25 and 2, times a base price of 2. At a base of 1 ports lost money even at full usage, so they shrank, and a market that ran short of shipping had all its trade scaled down. Traders pay it per unit of shipping they use, and ports are paid it per unit of capacity. It's set monthly, from the last weekly trade.
- Trade profit is the gap between local and world price, minus tariffs and shipping cost.
- An automatic trade AI opens routes where trade profit per trade job is well above average earnings, and closes unprofitable ones. It doesn't nudge volumes: it solves for the volume that brings the market's target price to the world price plus costs. It judges routes at target prices, so trade answers a shortage within the week, while the money a route makes is counted at actual prices. A market with no production of a good but some need for it, or the reverse, keeps a 1-unit minimum route. National ideas such as Closed Economy shut trade off.

### Infrastructure Efficiency [LIVE, untuned]
Infrastructure Efficiency replaced an older system, in which transport was a priced good, in October 2026.
- Each state has **transport supply** and **transport demand**. Supply is a baseline from population, infrastructure and road technology, plus railways, plus part of port capacity. Demand comes from each industry's method.
- **Supply from population is capped, and infrastructure raises the cap** (M07, Q103; 2026-12-25). The cap is 10, plus 9 for each undamaged level of HOI4's infrastructure in the state: 40 at 3.3 levels, the average person's in 1857. Roads only carry so much freight, so huge states, China's above all, can't industrialise on population alone. Two modifiers raise the cap further, an absolute one and then a relative one, and nothing grants them yet.
- **Under the cap**, each thousand people carry 0.0038, plus 0.0005 a level, times road technology. The cap matters where people are many, and in more and more states as road technology improves. `population_transport_supply` works both out.
- Their ratio sets the state's **Infrastructure Efficiency.** A shortage cuts throughput, down to a floor of 25%. Spare capacity gives a small bonus, up to +20%.
- It scales inputs and outputs, never jobs. Poor infrastructure makes workers less productive rather than unemployed, which suits poor, labour-heavy economies.
- Sectors depend on it to different degrees: farms 30%, resource extraction 60%, factories 100%, urban 50%. Subsistence doesn't depend on it at all.
- Railways and ports earn a fee per unit of transport, which is higher when the state is congested. Nobody pays the fee: the money appears and counts toward GDP (Q31). Ports also earn the shipping price on their shipping capacity. Railways and ports are national sectors like any other, except that a railway runs at what its own state needs to cover its transport shortage (`railway_utilisation`, 10–100%), not at the national target. A government-set sector target still overrides that.

## 4. The monthly loop

First, currency-market changes settle. M12 settles the previous month’s mining and trade flows into reserves, moves exchange rates and the price level, revalues cash and financial claims, and rebuilds bank totals. Every country then gets its GDP share of real base money. Every market leader moves its actual prices (market and world) toward the targets the last weekly tick set, and copies them to its members and their states. It then works out the market's PM/AM cache at the new prices (M04): what each sector in use makes, and what each method's inputs and construction cost. Then the market's investment headroom: how much more of each good it can take before the price falls below base (M10).

Economic crises then start, spread, ease or end (`crises_monthly`). Banks move reserves toward their confidence-based targets and fix the month's lending rates. Each country settles in rank order:

1. Last month's net budget goes into the treasury. AI countries adjust their budget, and the spending sliders' bonuses update.
2. Technology unlocks and their modifiers refresh. Each state's bureaucratic jobs and its share of active manpower are set.
3. Each sector's target utilisation steps toward what last month's margin calls for (M04). Companies lose holdings in states their country no longer owns, and pause, or are liquidated, when their debt is too high (M10). What foreign branches sent home last month becomes their parents' income, and companies' lobbying turns into influence (M17). Last month's investment opportunities are cleared, sectors over their debt limit pause their construction, and the country picks the sectors that will look for a new state (M09).
4. For each state the country owns:
   1. Construction and retooling are paid from reserves, cash and available bank credit before they progress, including the final month. An unaffordable project pauses and buys no goods. Finished projects add size.
   2. Prospecting searches resolve.
   3. Land and homes (`land_and_homes_monthly`): homes paid for last month are finished, old ones wear out, rent moves, the overcrowded fall ill, investors work out what they'd build next, and forests are cut or regrow.
   4. Pops settle last month's finances: overspending becomes debt for the classes that borrow, and wealth moves toward the level where spending meets the target. People are born and die, slaves are freed where the law says so, soldiers are drawn or returned, classes learn or forget, qualifications are gained and lost, Tribal pops settle, and peasants and the working class move between farming and industry.
   5. The state's base wage moves according to last month's labour market.
   6. Each industry's trailing margin moves toward last month's. A building that keeps losing money shrinks.
   7. Each industry's investment opportunity for the month, if it has one, this state's place as a new home for the searching sectors (M09), and the country's best seed for a new company (M10).
   8. Pops move between the working, middle and upper classes to fit the jobs on offer, within their qualifications.
   9. Everything is recomputed: arable land and subsistence, jobs and employment (bureaucratic jobs included), production and each industry's finances, the upper class's dividends from last month's sector accounts, who rents from whom, then each class's earnings, needs, taxes, confidence and targets.
5. The country works out the goods its industries and pops make and use, by sector and method rather than state by state, which its market reads until next month. Then each sector's national accounts: this month's revenue, costs and profit, then each company's accounts (M10), and the generic owner's profit tax, retained share and dividends, from the sector's less its companies' (M04). Then HOI4's offmap factories move toward last month's contract targets, and the Manufacturing Base and its targets are recomputed (M08).
6. Investment (M09): retained earnings, pops' investment and the government's lines come in, construction bills are paid, companies' earnings, losses and bills go through their treasuries and debt, companies sell plants and shares, and the month's opportunities are funded, best tier first, companies first in each tier, with the month's new company if there is one. Development programs then spend on what's left (M18). What's funded starts at once. Then companies buy each other, put spare money into branches abroad (M17), and pay out what they can't use. Branches send their parents what the law allows.
7. Market leaders recompute supply, demand and target prices for their whole market from the members' totals, the market screen's statistics, and GDP.
8. The budget is recomputed: taxes, spending, debt and interest.
9. Statistics and graphs, including each country's yearly inflation, and every three months its GDP per head, unemployment, inflation and income inequality (a Gini over the classes) for Macro → General. None of these feed back into the economy. The boom and recession check would run here from the second year, but it's switched off during the rework.

After all countries have settled, banks retain interest received, pay dividends when sufficiently capitalised, and repay emergency loans. This keeps foreign interest independent of country processing order. GDP money shares refresh.

Last, the world's figures for Economy → Global are added up once (`world_update`): GDP, population, unemployment, inflation, trade, every good, industry, bank, exchange and company, their history, and Global News. They're in the base currency. Nothing in the economy reads them.

Weekly: markets recompute supply, demand and target prices with current trade and military demand, from each member's goods totals of its last monthly tick (industries and pops only change monthly), the global market updates, the trade AI adjusts routes, and trade flows recompute. Actual prices don't change during the month. Trade stays weekly so that HOI4's military factories get their resources within a week.

**The lags matter.** Wages react to last month's labour market, target utilisation to last month's margins, investment to last month's accounts, and pops act on last month's earnings. These one-month delays are a big part of why the economy can swing (see section 6).

## 5. How the pieces work

### Production and employment [LIVE]
- An industry's potential output comes from its size and method. Actual output depends on how fully it's staffed, Infrastructure Efficiency, economy of scale (bigger industries in one state get up to +20%), and national and sector modifiers.
- Partial staffing is slightly more productive per worker: a half-staffed plant makes about 59% of its full output.
- **Target utilisation (M04)** is the hiring decision, made nationally for each sector: the share of its jobs on offer, from 10% to 100%. Every sector starts at 80%.
  - National margin above 10%: it rises, by 1 point plus half a point per percentage point of margin beyond 10%.
  - Margin below 0: it falls the same way.
  - In between: it holds steady.
  - It moves at most 5 points a month. The old per-industry targets could jump 20 points.
- **Local shift:** each state-industry works at its sector's target, shifted up to 5 points by how its own trailing margin compares with the national margin.
- Jobs are filled by pops of the matching class. If a state is short of a class, every industry there, and the bureaucracy, is short-staffed in proportion. Slaves take working-class jobs first.

### Profit and where the money goes [LIVE]
- **Revenue:** output sold at the market price. Railways and ports get their transport fee instead. A state-industry stores only what the accounts add up (revenue, inputs, payroll, maintenance) and a trailing margin. The industry screens work out the rest.
- **Costs:** wages (base wage × the class's multiple × employees, with only food and clothes for slaves), inputs bought at market price, and **maintenance**. Maintenance is a fixed upkeep of about 3% of build cost a year, paid even on idle capacity.
- **Sectors keep the accounts (M04).** Every industry token except subsistence farms is a national sector. Each month a country adds up each sector's revenue, inputs, payroll and maintenance from its states into one record (`sector_*@<sector>`), with its operating profit and margin. The record also holds what a national screen shows (Q91): jobs and employment per class, transport, construction and retooling under way, reserves, and the method mix.
- **The generic owner** is the sector less its companies (M10): its size and profit are the sector's less what the country's companies hold and earn.
- **Profit** pays corporate tax when it's positive, at the country's rate. The sector keeps `global.sector_retained_share` (30%) of what's left as **retained earnings**, scaled by investment appetite from incentives, and pays the rest as dividends. Retained earnings repay the sector's debt, a share goes to the general investment pool, and the rest is its capital (M09). Employees get no bonuses: wages are their share.
- **Loss** uses sector capital, then available bank credit up to its collateral limit (M11). Owners cover a refused operating loss through negative dividends. Interest is in sector accounts; companies have their own interest expense.
- **Dividends** are paid by size: each state's upper class gets the generic owner's dividend per size × the generic size it owns there, a month later. Peasants' rent and the rent on private homes go to their own state's upper class directly.
- **Ownership:** the upper class owns every industry's generic share, its size less what the owning country's companies hold. Companies can own slices of an industry (see below).
- **The PM/AM cache (M04).** Each market works out, once per price change, the value of one bundle of each sector's goods and what each method's inputs and construction cost. Each country applies its own sector and method modifiers, and each state its local factors. The industry screens and getters read the same values.

### Manufacturing Base and HOI4 factories [LIVE, M08]
- **The Manufacturing Base** is the total size of a country's manufacturing industries (the Factories category), plus what focuses, decisions and events have added. Idle plants count: the state contracts factories that exist.
- **Hand workshops count for a fifth** (since 2027-01-01): textile mills, consumer goods factories and tooling workshops on their first method, without machines (`global.manufacturing_hand_share@`). Without that, China's and Austria's weavers gave them more factories than France. Modernizing them builds the base.
- **Contracts:** the state contracts a share of the base, set by its economic mobilisation law: 5% under either isolation law, 10% in a civilian economy, then 20%, 30% and 40%, up to 50% under total mobilisation. The AI follows its law like the player. Idle factories cost nothing.
- **Market leaders get a duplicate of their market's military resources** on top of their own production, by design (as in Victoria II): a market that makes 500 steel gives its leader another 500. Members keep their own.
- **The split:** the contracted factories divide 20% civilian, 50% military and 30% naval to start. Only the player changes it, in a popup opened from the production screen. A country without a coast gives the naval share to the military.
- **HOI4's factories** are those contracts, held offmap. The contracts are targets, and the factories move toward them gradually, so a law change can't swing a war overnight: each month civilian and military factories close a tenth of the gap, dockyards a twenty-fifth, and cuts a quarter, by at least one factory. A switch to War Economy gets half way in about 7 months. Startup puts the factories at their targets. Nobody can build a factory on the map, and history has none.
- **Cost:** each contracted factory in use costs £0.02M a month (`global.manufacturing_contract_cost`), a mandatory military budget line. The money goes to no one, since contracts don't take output from the factories yet; the planned option (b) would have the state buy that output.
- **Content** that used to add or remove a factory adds or removes ten factories' worth of base, so at the civilian economy's share it's still about one factory in use. It moves the targets, and the factory arrives at the usual pace.
- **Military resources:** a production-screen resource is a tenth of a good. Equipment costs ten times the resources it did (ships twice), so land equipment needs the same goods and ships a fifth. Only part of a country's resources reach the production screen: the economic mobilisation law's share, from 10% (undisturbed isolation) to 80% (total mobilisation), shown above the resource grid. Military production buys a tenth of a good for each resource it uses, at the market price.
- **Upkeep of units:** a land unit uses less in a poor country, whose soldiers live as its people do: a share of its goods equal to GDP per head over £3.2 a month, from 2% to 100% (`military_upkeep_share`). Ships use the same everywhere, a fifteenth of their listed goods. Better bureaucratic efficiency wastes less of both.

### Wages [LIVE]
- Each state has one **base wage**, and each class earns a fixed multiple of it.
- It floats monthly on the private labour market: private working- and middle-class jobs against the working class, the middle class and the slaves with a job. Bureaucrats are left out, since the government pays the going wage. If jobs exceed workforce (more than 99% utilisation), wages rise. Below 95% they fall, about five times more slowly, so wages are sticky downward. Between those bands they hold. The change is capped at ±2% a month.
- **Bargaining power** (Q207, `bargaining_power` on the state, -1 to 1) moves that band by up to 10 points. Strong workers win raises while some are out of work. Weak ones get none even when hands are short, and their wages fall up to twice as fast when people are out of work. Slaves lower it by their share of the workers, and the modifier `labor_bargaining_power` is there for unions, laws and events.
- There's a floor: the working class never earns less than subsistence farming would give it.
- It's seeded at game start from history. A state's own value wins, then the country's, then a default for its technology tier, which rises from about 1.2 for tribes to about 4 for early mechanisation.
- Wages are a cost for industry and income for pops. A tight labour market raises wages, which squeezes margins, which slows hiring.

### Pops: income, spending, wealth and debt [LIVE]
Built in M03. Pops hold no savings.
- **Income** is gross: a small universal base income, plus wages (or the subsistence share for peasants), and for the upper class its dividends, which include peasants' rent, rent on private homes, and what homes and farms paid for private land. Slaves get nothing. Income tax is charged on all of it.
- **Taxes** are part of what a class spends: free-class income rates, poll tax and marginal income slices, asset taxes, and sales tax on selected purchased goods. Slaves are untaxed. Corporate tax is paid by sectors/companies before dividends. M13's welfare and patronage transfers are added after income taxation.
- **Investment:** the middle and upper classes put a share of their after-tax income into the investment pool (`middle_class_investment_contribution_factor`, base 10%, and `upper_class_investment_contribution_factor`, base 20%, at most 80%), scaled by incentives. It goes into the general investment pool (M09).
- **Wealth,** from 1 to 200, sets each class's basket of goods (it was called standard of living until M03). The wealth-1 basket is worth `global.pops_base_spending` per thousand pops a month at base prices: 0.1 since M01, cut from 0.3, which had pinned food at its cap. Food comes first. Textiles, consumer goods and services follow, then luxuries from around wealth 21, and later electricity, appliances, vehicles and computers. The basket's value roughly doubles every 10 levels. It's defined in base-price value and bought at market price, so expensive goods squeeze pops. A separate SoL, worked out from wealth plus things like pollution, comes later.
- **Technology gates needs.** If a good isn't available yet, such as electricity, an older substitute fills the need. A state's electrification shifts the basket over time, although nothing sets electrification yet.
- **Target spending** = (income − investment) × consumer confidence. Spending is goods, rent, taxes and debt repayments. Each month, wealth moves toward the level where spending meets the target: progress builds by `global.pops_wealth_speed` (6) × the gap ÷ goods spending, and each whole point moves wealth one level.
- **Debt:** for the working, middle and upper classes, spending above income after investment becomes debt (`pops_debt@<class>` on the state). They repay 4% of it a year as part of their spending, and half of any surplus repays more. The rest of a surplus disappears. Since M11 the owner's bank charges interest, approves the spending it can finance, and holds the country total. Refused credit cuts the goods purchased and their sales tax. Debt above 24 months of after-tax income after an income collapse, or the debt of an empty class, is written off against bank capital. Peasants and slaves don't borrow, so a peasant's target is capped at its income.
- **Consumer confidence,** from 0.2 to 2, starts from national modifiers (100 at peace, plus a stability bonus). Debt repayments lower it by their share of income, and faster once that share passes what pops tolerate (10% plus a little from banking and consumer confidence). Above 1, the classes that borrow spend more than they earn, and their debt grows until its repayments take half of confidence's excess over 1, as a share of income. At ENG's 108.7 that's about 4% of income, from a debt of about 13 months' income, which takes decades to reach.
- **Peasants** live mostly off their own farms. Only about 20% of subsistence output reaches the market, and only about 20% of their needs show up as market demand. They pay for all of their basket out of their subsistence income: the 20% they buy at market price, and what they grow at base price, the same value their income gives it (M05).

### Pops changing class [LIVE]
- Each month, pops move toward the jobs on offer: a class short of workers takes them, in proportion, from classes with too many. Total population never changes in this step. Slaves never change class here, and Tribal pops only settle as peasants.
- If the working and middle classes are short of hands, peasants join the working class, at a rate limited by arable land and never more than the shortfall. Fewer come where homes are short, but always at least a quarter. If the working class has too many and wages are low compared with farming, its surplus goes back to the land.
- **Peasants** also leave for the middle class when the working class has nobody qualified for its jobs. The qualified ones go first.
- **Qualifications** are kept for each class in each state (`qualifications@<class>`, Q158), in thousands of qualified people. The middle class needs 1 per head and the upper class 2. A class can only send up people it has qualified beyond its own needs, and what they need goes with them. Moving down loses nothing.
  - **Gains:** the class's own literacy, schooling and higher education, its wealth above level 10, and the share of the workforce already middle or upper class.
  - **Cuts:** half for marginalised cultures, a tenth for cultures that are neither primary nor promoted, and serfdom laws can cut peasants' gains, all through modifiers. Slaves and Tribal pops gain nothing.
  - **Losses:** 0.5% a month of what a class doesn't need itself.
  - **Start:** each class starts with exactly what it needs, so growing the middle class always waits on new qualifications. It's meant as a major barrier to industrialisation.

### Births and deaths [LIVE]
Built 2026-12-29 (Q177), `population_monthly`. HOI4's own growth is off.
- **Births** fall as people get literate and wealthy. HOI4's Monthly Population modifier (laws, ideas, focuses) adds to them or cuts them.
- **Children who die young, and disease,** fall with literacy, wealth, the Healthcare budget and medicine (`disease_deaths_factor`), and rise where peasants are very poor. So a country that develops first grows faster, because fewer die, and later slower, because fewer are born.
- **Famine** starts where peasants are too poor to eat, or from an event or focus (`start_famine`). It kills only peasants and workers.
- **Overcrowding** adds deaths in the cities (Homes, below). Everything else is one flat rate.
- **Everyone counts,** Tribal pops too: births and ordinary deaths are shared among the free classes by size. Slaves have their own (see "Slavery").
- **Countries outside the economy** (AFR and UCT) grow at a flat rate once a year.
- Events and focuses that add or take people still work, and reach the classes the next month.
- **Where to see it:** the population tooltips on Economy → States, for one state and for the whole list, and Population Change on a state's Population tab. The population tooltip on HOI4's own state screen says 0%, because it only knows HOI4's growth.

### Homelands and assimilation [LIVE]
Built 2026-12-29 (decisions.md Q182, Q190, Q196–Q198), `assimilation_yearly`. Each state has its turn once a year.
- **Homelands:** each state is a homeland of certain cultures, as in Victoria 3. A culture never assimilates in its homeland. The culture tooltip on the state screen marks them. Focuses and events can add or remove one (`add_state_homeland`, `remove_state_homeland`).
- **Who assimilates:** Tolerated cultures outside their homelands join the state's largest Primary or Promoted culture. Marginalized cultures don't, and neither do people where nobody is Primary or Promoted.
- **How fast:** 2% a year, 3.5% for cultures of the same family and 6% for the same group, times the share of the state that already has the culture they join. National and state modifiers can speed it up or slow it down.
- **Laws and ideas:** Cultural Exclusion (+25%) and Quota Migration (+20%) speed it up. Multiculturalism (-50%), No Borders (-30%), Encouraged Immigration (-20%) and No Migration Controls (-10%) slow it down. Ideas can too, such as the USA's Promotion of Assimilation (+25%).
- **Accepted cultures blend too:** a Primary or Promoted culture outside its homeland joins a larger one of its own family that is Primary or Promoted, at four times those rates. That slows to a crawl where it's 10% of the state or more. So New Yorkers in Kansas become Midwesterners, and Yankees in New England stay Yankees (`assimilation_own_yearly`).
- **Resilient minorities** (Jewish cultures, Romani, Domari, Amish) assimilate at a tenth of that.
- **Tiny groups,** under 1% of a state or 100 people, join at once. Homelands are safe, so are groups that got newcomers since the last turn (unless under 100 people, or an accepted culture with a larger relative there), and resilient ones only go under 100 people.
- **Religions** don't convert. Only a handful of people (under 100) join the largest one, and the Druze and Jews not even then.
- Occupied states stand still.

### Migration within a country [LIVE]
Built 2026-12-30 (decisions.md Q179–Q188), `migration_monthly`. Every country has a turn once every three months.
- **Push:** every state has one, 1 in ordinary life. Crowded land, unemployment, crowded homes, hardship and occupation raise it.
- **Who leaves:** the middle class most, then the working class, as far as their wealth pays for the trip. Peasants only leave when push is above 2. The upper class and Tribal pops never move, and slaves only when they are sold or escape (see "Slavery").
- **Pull:** open jobs, free farmland and the towns already there, times wages, less where homes are crowded. Everyone who leaves goes into one pool, and each state gets a share of it by its pull. Nothing is random.
- **Where they settle:** states first take people of cultures that already live there. People in their homeland leave less and are drawn back more. Marginalized people leave twice as fast elsewhere. Empty places get settlers too: a state with fewer than 2,000 people gets at least 200 of those on their way each turn, as far as its land feeds them (2027-01-01).
- **What they bring:** their schooling, qualifications, culture and religion. Those who aren't middle class become peasants where there's land and workers where there are jobs.
- **Refugees** leave states an enemy occupies, poor or not, about 0.2% a month. Nobody moves in.
- **Hardship** starts high in Ireland, comes from famine and events (`add_hardship`), and fades over 25 years.
- Laws, ideas and events can use `migration_pull_factor`, `migration_push_factor` and their `local_` versions for one state.
- **Encourage Settlement** (Q186) is a paid order for one state, on its Population tab. It doubles the state's pull, for people from home and abroad. The government pays a year of the state's wage for everyone who moves in, under Construction in the budget. It runs until it's stopped, the state changes owner, or fewer than 1,000 more people would have land or a job there. The migration law's limit still holds. The AI doesn't use it.

### Migration abroad [LIVE]
Built 2026-12-30 (decisions.md Q179–Q188), in the same turns.
- **Who goes:** some of a state's leavers, about 15% in ordinary life. More go the better people live elsewhere (average wealth) and the higher push is, up to 90%. That's why most of the Irish go abroad.
- **Where to:** they wait in one pool for the world, about four months on average, and each country takes a share of it. The share follows its states' pull, times the square of how much better people live there than in the world as a whole. A country takes four times as many of a culture that already lives there, and half as many again if it accepts them.
- **How many at most:** what the Migration law allows (`immigration_limit`), and no more than there's land and jobs for.

| Law | In a year, at most | Who |
|---|---|---|
| No Borders | 3% of the population | Anyone |
| Encouraged Immigration | 2.5%, draws 50% more, and poorer people can pay for the trip | Not Marginalized cultures |
| No Migration Controls | 1.5% | Anyone |
| Regulated Migration | 0.75% | Not Marginalized cultures |
| Quota Migration | 0.3% | Accepted cultures, few Tolerated ones |
| Contract Labor | 0.75%, plus contract workers | Anyone |
| Closed Borders | Nobody in or out | |
| Deportation | Nobody in | 2% of Marginalized people are sent abroad a year |

- **Contract workers:** under Contract Labor, plantations and mines that are short of hands hire poor peasants (wealth under 9) from any country whose borders are open, up to 3% of the population a year. They arrive a turn or two later.
- AFR and UCT take no part.

### Homes [LIVE]
Built 2026-12-29 (decisions.md Q163–Q176), in `_economy_industries.txt` under "Land, Homes & Forests". On screen: Economy → States → Land, the Budget's Housing row, and Rent in Macro → General's class panel.
- **Who needs one:** the working, middle and upper classes. Peasants house themselves, slave owners house slaves, and Tribal pops need nothing. Each state has one stock of `homes`, in thousands of people, part of it the state's own (`homes_public`).
- **What they cost:** wood, iron, tools and services at market prices, plus the land. Better-paid workers get better homes. Where land is dear, homes are built denser, which takes less land and more goods, steel most of all. City technologies and Land Development laws change all of it.
- **Rent** (`homes_rent`) heads for the usual 7% yearly return on a new home, 3% higher for each 1% that homes are short and lower where they stand empty, up to 30% of a worker's income. The working class rents. The middle class owns more of its homes the richer it gets, from wealth 15 up, and rents the rest. Rent on private homes is the upper class's income, and rent on public ones is the government's.
- **Who builds:** the general investment pool, with everything else in the same ROI tier, as long as homes are short and return over 4% a year. At most 1% of a state's homes a month.
- **Too few homes:** rent rises, fewer peasants move in, and once over 5% of city people have no room, some die of disease each month and stability falls (up to 5%, the `overcrowded_housing` modifier). Sewers, slum clearance, healthcare and some laws save lives.
- **The government:** the Housing law decides what the Housing budget (`housing_level`) does. Housing Assistance pays part of workers' rent, 20% more of it at each level, up to 80%. Social Housing and State Housing build public homes where they're most needed. Housing Projects do both. No Public Housing forbids it all. Under the last three the government can also order homes in one state (`state_homes_order`): 5% of what it needs, over 12 months.
- Occupied states build nothing.

### Education [LIVE]
- **Levels:** peasants and the working, middle and upper classes each have literacy, schooling and higher education in each state (`pops_literacy@`, `pops_schooling@`, `pops_education@<class>`, in %, Q156). Slaves and Tribal pops have none. State and country figures are averages over everyone.
- **Access** (Q157): laws and technologies give everyone a base (`literacy_access`, `schooling_access`, `higher_education_access`), and a bit more for each wealth level (`wealth_literacy_access` and so on). The Education budget line scales the base from half to one and a half, and what wealth buys half as much, both times administrative capacity (`education_access_update`). Nobody is schooled who can't read, or goes on without schooling.
- **Change:** a class moves toward its access by 0.1 points a month plus 2% of the gap, up or down. Nothing changes in an occupied state.
- **The start:** history sets a state's averages (`pops_literacy_percentage` and so on), and the classes share them out by what each has access to. Britain starts at Very High education spending, which holds its 60% literacy under Religious Schools.
- **What it does:** qualifications; research speed (5% at full literacy, 0.5% for each point of higher education, on top of the Research line); output (2% at full literacy, plus 40% of the middle class's share of an industry's jobs); and the pace at which Tribal pops settle.

### Government budget [LIVE]
- **Revenue:** the taxes above, corporate tax on positive generic-sector/company profit, per-good import/export tariffs, public-enterprise dividends, and the state's property: rent on public homes, half the rent of idle state land (`global.state_land_rent_kept`, times collection), and land sold to builders (`state_property_revenue`, in Other Revenue). Taxation-level laws multiply tax rates independently of budget adjustments. Tax efficiency starts at 100% and can reach 200%, less for old-fashioned bureaucracies (Hereditary −30%, Venal −20%, Patronage −10%, Appointments −5%). It and administrative capacity scale collection (`tax_collection_factor`), of tariffs too. Budgets stand for all levels of government, local ones included. Tax bases are cached nationally; the detailed M13 section below explains settlement.
- **Spending:** administration (the bureaucrats' pay, plus the law's costs), military payroll (manpower × average earnings), factory contracts (M08), military procurement (goods for equipment), research, construction (builds the government pays for), projects, subsidies, order and intelligence, and social spending, which includes the Housing budget.
- **What a service costs** comes from its law, and has two parts: pounds a month for each 1,000 people (`_cost_per_kc`) and a percent of GDP (`_cost_per_gdp`). The first makes a base level of care or schooling too dear for a poor country. Content can add to administration, order, education and healthcare with `administration_cost_per_kc`, `administration_cost_per_gdp` and so on, where the GDP ones are fractions (0.01 = 1%).
- **The Budget tab** has a button for each level of each tax and spending line, what each line costs and does, and the sectors that share the industrial subsidies (Q160). Hovering over a level shows what it would cost or bring in a month, the change from now and its effects (`eco_ui_refresh_budget`). Tariffs can't be set until the trade tab exists (Q162).
- **Adjustments have daily PP upkeep.** VL/L/M/H/VH uses −.02/−.01/0/.02/.05 with different weights for taxes, expenditure and per-good tariffs. Spending buys law-bounded benefits such as organisation, morale, reliability (HOI4 has no country-wide reliability modifier, so maintenance changes attrition and air accidents by the same amount), research, education, population growth, stability and construction speed. The former slider-based tax stability/war-support/incentive penalties are replaced by this system. Tariffs are set on the Trade screen, every good at once, by the country that leads its market (two rows under the shipping capacity, until that screen is rebuilt).
- **Debt:** a negative treasury becomes debt, domestic or foreign. Interest starts around 5%, is cheaper for great and secondary powers, and rises when the lending pool is scarce. The *debt level* tracks debt against annual GDP. Passing roughly 200% fires **bankruptcy**: debt is wiped and spending is cut, but stability takes a heavy hit. Lower stability means lower productivity and consumer confidence, so pops spend less. Interest on what a country borrowed at home goes to its upper class, who hold the bonds (`bond_interest_per_upper`).
- **Borrowing and repaying** (the Government Debt panel, opened from the Budget tab, 2027-01-01): the player picks a lender and an amount. Investors at home lend up to 24 months of GDP, and other countries what their banks have left, but nobody lends past the debt limit (level 50). Repaying "all lenders" starts with the debt that costs most. The AI repays a tenth of whatever it has above half a year of revenue each month, while its budget is in surplus.
- **Debt switch:** debt is on since 2026-12-31 (M14). `global.eco_debt_enabled = 0` skips every starting debt, sets both interest rates to 0 and stops bankruptcy. Deficits still borrow up to the lending cap (24 months of GDP). Past it, the treasury goes negative with no consequence.
- AI countries raise taxes and cut optional spending in a deficit, while preserving recruitment when bureaucracy is short. A deficit under 10% of revenue (`global.ai_budget_ease_margin`) that the treasury can cover for a year is left alone. With money in the treasury and a surplus over 10% of revenue, the AI eases one line a month back toward normal: public services first, then taxes, then the rest. With every line at normal and over a year of revenue saved, it raises education, healthcare, public works and infrastructure to High, then lowers income, asset and sales taxes to Low. Universal solvency is not yet achieved on the stripped test map; see the M13 audit.

### GDP [LIVE]
- A state's GDP is value added: each industry's revenue minus the goods it bought (M04). That counts subsistence food peasants eat themselves at base price and transport fees. The rent tenants pay for homes counts too. Government buildings' output counted until M08 removed them. A market's GDP, added up when its leader ticks, values each member's last month at that month's prices.
- **Money scale:** 1,000 money units = £1 million, and every flow is per month. The historical UK national income in 1857 was roughly £665M a year, which would be about 55K a month. That's the reference scale for the rebuild, not a value the game currently hits.
- GDP drives debt ratios, administration cost, each country's share of market trade, and the statistics screens.

### Investment [LIVE, M09]
All of it is in `_economy_investment.txt`, whose header explains the flow.

**Where the money comes from:**
- **Sector capital** (`sector_capital@`) is what each sector keeps of its profit, so profitable textiles build more textiles. Retained earnings repay the sector's debt first. Then `sector_capital_mobility` of them (20% before laws, for the financial-system laws to set) goes to the general pool.
- **The general pool** (`investment_fund`) also takes the middle and upper classes' investment, the government's development programs for the whole economy and, for AI countries, their automatic development payment. A sector new to a country can only be built with it, or with the government's money. Bank credit is live in M11; foreign capital follows the later currency and company milestones.
- **The infrastructure fund** retains the M09 construction mechanism and any existing balance. M13's Infrastructure Subsidies line instead pays baseline capacity support and grants to railway/port owners; it does not top up this construction fund.

**Development programs (M18):** the player can pay for growth, from Macro → Sectors. A program has a sector (or the whole economy), a recipient who owns what's built (private investors, the state or one company), a goal, and a monthly payment for a number of months.
- A sector's program keeps its money in its own pool. It's spent after all private investment, on what that left: plants, upgrades and prospecting. What's unspent at the end, or when it's cancelled, goes back to the treasury.
- **Jobs** builds past the market's room and starts with the most jobs for the money. **Growth** keeps to it and starts with the best return. **Cut Imports** may build as much as the country imports and starts with the most goods for the money.
- A whole-economy program pays into the general pool, where investors decide.
- All programs together can take 5% of GDP (`global.government_investment_max`). Some laws forbid them. The AI doesn't start any yet.

**Opportunities**, one per state-industry a month, and none while it's building or retooling:
- **More of an existing plant,** while its sector's target utilisation is above 80%: up to size × (utilisation ÷ 80% − 1), within its known deposits, free farmland and the state's free labour (unemployed, peasants and 3% of the employed).
- **A first plant in a new state** for each sector that looks for one. That's sectors that want to grow, and, when the general pool can afford it, the best sectors new to the country. The search is shorter for small countries, and each sector opens at most one new establishment a month.
- **An upgrade** to the sector's newest PM or AM, priced as the plant would be against the plant as it is. A plant that could also expand offers whichever pays better.
- **Prospecting,** by an RGO that wants to grow but works all its known deposits.
- **Railways and ports** (Strat, 2026-12-21), by private investors like any other industry. Their ROI also counts what the state's other industries would gain from the relieved shortage (`investment_transport_benefit`, scaled by `global.investment_transport_benefit`), so transport gets built where it's worth it even when its own fees wouldn't pay. New railways need a state short of transport, and new ports a coastal state and a shipping price above base. Existing ones can expand and upgrade. The infrastructure fund then builds only what private investors leave.

Each opportunity is ranked in an **ROI tier**, a year's operating profit over a level's full cost: Exceptional over 20%, Good 10–20%, Fair 5–10%, Marginal −5% to 5%, and anything lower is ignored. A sector's tiers show how much each can absorb, at capital cost.

**Funding**, best tier first:
- Upgrades and prospecting are funded whole.
- Expansions are funded **pro rata by sector**:
  - each sector's capital pays the investment cost (25%) of as much of its own as it can;
  - the general pool funds the same share of every sector's remainder, at full cost;
  - within a sector, the money builds whole projects in turn;
  - a project the money can only part-fund needs the sector's minimum: a full level in the month after the sector last started one, falling 0.1 a month to 0.1, so money waits and builds up instead of opening slivers that hold a plant for a whole build (Q126). Pool money a sector declines goes to the tier's other declined projects, and what's still left waits for next month.
- What's built belongs to the sector's local owners.

**Market headroom (M10, Q147, Q148):** expansions and new plants are cut to what the market can still take before a good's price falls below base: demand less supply, trade included, less what the construction under way anywhere in the market will make. It's worked out once a month on the market leader, each country's funding uses it up in rank order, and a sector that makes several goods gets the value-weighted mean of their headroom. Upgrades, prospecting, railways and ports aren't limited.
**Two sites at once (2027-01-01):** an industry in a state can have two construction sites, so one under way doesn't block the next for two or more years. New levels join the payer's own site while it's under 3 months old, and otherwise start the second. The second becomes the first when that one is done. Investors count both when they judge what the market can still take.


**Surplus capital (M10, Q150):** after the month's funding, a sector's capital above its reserve, the bills it still has to pay plus 10% of its plants' value, goes out as its dividends.

**Construction bills and debt:**
- The goods are bought over the build time, and their cost comes from the money the pool set aside, then the sector's capital, then available sector bank credit, with interest (M11). Payment comes before progress, including the final month; unaffordable work pauses.
- A sector whose debt passes half of its plants' value pauses its construction until retained earnings bring it down.

**Capacity decay:** a building whose trailing margin is below −5% loses 1% of its size a month, every owner alike (M10).

### Companies [LIVE, M10, M15, M16, M17]
- **Slices:** companies own slices of state-industries by size: a size-14 mill might be 2 levels Company A, 4 levels Company B and 8 levels generic owner. The plant keeps one PM and AM and one workforce, but each company applies its own bonuses to its own slice, and the plant is its owners' slices recombined, as if each had its own copy of the mill sharing the workers. A company's slice earns its share of the plant's output and inputs at its bonuses, and pays its share of wages and maintenance by size.
- **Bonuses:** +10% throughput in a private or public company's primary industry, less as it grows complacent and none if it's state-owned; up to +10% in each of its departments for its share of that market; up to −15% inputs for what its other departments supply; its research (below); plus whatever history and content give it.
- **Accounts** are national: revenue, costs, profit, corporate tax, research, retained earnings and dividends. What a company keeps in its treasury is the sectors' retained share (30%, scaled by incentives) times a figure its behavior sets. The rest goes to its owners by share. A loss, and construction bills, come out of the treasury, then borrow from the bank within its credit and collateral limits (M11). Interest is a cost in the accounts. Its construction pauses above half its plants' value, or whenever it cannot pay the bill before progress.
- **Investment:** in each tier, before the sectors, each company funds the expansions, new plants and prospects in its departments' industries, in its own country, whoever holds the plant. What it builds becomes its holding. It pays a quarter up front, and the bills follow. An upgrade to a plant several owners share is paid by each, by size, and goes ahead only if all can pay.
- **Founding:** each month the country's best profitable plant (Good or Exceptional ROI, at least 2 levels of generic size, its ROI halved for each company already in that industry and divided by 1.2 for each company the country has) can incorporate, if its market has room for another level. The general pool puts in the new company's reserve, 10% of the value of its holding, and gets that part of its shares. The new company, headquartered in that state, takes half the plant's generic share.
- **Surplus:** after each month's funding, a company pays out as dividends whatever its treasury holds above its reserve: the bills its construction still has to pay plus 10% of its asset value (more while it's growing fast or saving for a takeover). Sector capital above the same reserve goes out as the sector's dividends. Nothing is paid out while in debt.
- **Changing hands:** a holding works for its company only while its country owns the state. When its country loses the state, the holding goes to the company's branch in the new owner's country, opening one if needed, as far as the laws there allow. The rest passes to the new owner's generic owner, and a company left with nothing is liquidated.
- **Failure:** a company whose debt passes its plants' value, or whose operating bills cannot be financed, is insolvent. Bonds count as debt. The player can bail it out once in five years, paying its debt down to half its plants' value for new shares in it, reorganize it, or let it fail. A bankruptcy policy (`company_bankruptcy_policy`) can answer for the player: ask, always close, bail out or reorganize. When a bailout or reorganization isn't possible, the player is asked. The AI reorganizes it if it can, and otherwise lets it fail. A failed company's plants are sold to the generic owner at 60% of their value (`global.company_liquidation_price`, more with Creditor Liquidation), and its lenders share that and its treasury. Banks and bondholders lose the rest. Anything left goes to the general pool, less the government's share. Unpaid bills only make it insolvent after more than 3 months, and if they're above 5% of its plants' value (since 2027-01-01: before, one unpaid bill was enough). In an economic crisis creditors wait less.
- **Reorganization** (anywhere since 2027-01-01, as courts did before there were laws for it): for 9 to 36 months, or 6 to 24 under Debt Restructuring, the company pays half its interest and no dividends, sells plants, starts nothing and has half its bonuses. At the end, debt above 40% of its plants' value is written off, and the banks and bondholders get 20–50% of its shares for it. The rest of its bonds pay 5% at most. Once every five years.
- **Bonds** (2027-01-01, light version): companies, and the local owners of railways and of ports, sell them to the investment fund. Each has one total and one rate. They pay for construction, replace bank loans when they're cheaper, and cover bills the seller can't pay, for as long as investors buy. They allow debt of up to 65% of the plants' value instead of 50%. The rate starts from the policy rate plus 2 points, with up to 2 more for debt, and a hundred-and-twentieth is paid back each month. Investors buy nothing above crisis severity 50 or soon after large losses, and leave a borrower who loses money before interest, except in a mania. Railways and ports start the game with bonds for a quarter of their value.
- **Shares:** investors (the investment fund and the HQ state's upper class), the government, the banks and the company itself can hold them. A share is worth the company's equity, raised by good margins, growth and research, over the shares outside its own hands. The value of its plants still decides what it can borrow and when it's bankrupt.
- **Going public:** a private company that's three years old, big enough and profitable sells new shares and joins its market's stock exchange. Public companies sell more when they're short of money for growth or owe a lot, and buy their own back when they have cash to spare.
- **Stock exchange**, one per market: an index of public companies' share prices, chained from 100. Prices follow what companies are worth and the market's mood, which follows investor confidence, interest rates and recent gains, so booms feed themselves. The further prices run ahead, the higher the bubble risk. In the first two years of a game rising prices only follow companies' results, which are still settling. Above 50 it can burst: prices fall below what companies are worth, banks lose confidence, and investors stay careful for a year.
- **Behavior:** each company is in rapid growth, monopolization, expansion, optimization or crisis management. That sets what it keeps, what it spends on research, how good an opportunity has to be, how much cash it wants first and what it saves. It keeps one for at least a year, except in a crisis.
- **Complacency** (0–100) rises with market share, steady profits, grants and government ownership, and falls when a company loses money or ground. A complacent one researches less, pays out more and loses up to half of its 10% bonus.
- **Research** is paid from profit, to the middle class. It builds know-how, which gets old, and gives up to +10% throughput, +10% output, −10% inputs and +30% construction speed. It also fills a bar: each breakthrough gives the country a 25% research bonus for one technology in the company's line of work.
- **Departments:** a company that leads its market can open up to four, in industries that supply or buy from its own.
- **Mergers:** companies growing fast or after a monopoly buy rivals, suppliers and customers in their own country, in cash, loans and new shares. The companies of 1857 make their first deals over years 2 to 12, so they don't all merge at once. They can't buy their way past the law's share of a market (`company_market_share_limit`): 50%, or 25% under Anti-Trust Regulation, and no limit under Industry Titans and Royal Monopolies.
- **The government** (Macro → Companies, 2026-12-22, player only so far) can:
  - **Nationalize** a company: it buys the shares it doesn't have at the company's value × (1 + `nationalization_cost_factor`), which property laws set. The money goes to the owners, the company loses its focus bonus, and its dividends go to the treasury.
  - **Privatize** a state-owned one, if the general pool can pay its value, or less where weak property laws make nationalizing cheap. Privatize All sells every one investors can afford.
  - **Found a state company**, by building a plant or buying out half of what a plant's local owners hold (`global.company_buyout_share`). Laws that forbid government investment forbid it.
  - **Give grants** to one company, 0–0.8% of its assets a month (`global.company_grant_rates`), as part of subsidies. Laws that forbid subsidies forbid them.
  - **Close down** a state-owned or bankrupt company.
  - **Buy and sell shares** of a public company, a tenth of it at a time (`company_buy_stake`, `company_sell_stake`).
  - **Order a behavior** for a state-owned company (`company_order_behavior`).
- **Names** (`company_name_pick`) start with the headquarters state's name, a family name, another word or, from 1950, a modern brand. No first word is used twice while an unused one is left.
- **At startup:** two test companies, Horrockses, Miller & Co. (half of Lancashire's textile mill) and Powell's Steam Coal (Wales's coal). Their holdings are state history data.
- **Foreign branches (M17):**
  - A company with money to spare builds in other countries through a branch, one per country. It takes places local investors left, or asks a country where its goods sell well to find it one.
  - A branch is a company slice in the host's sectors, pays corporate tax there and uses the host's banks. It isn't on the stock exchange.
  - Foreign investment laws set how much of an industry foreigners can hold (`foreign_company_limit`: 25% without a law) and how much of a branch's dividends can go home (`profit_repatriation`: 60%). What goes home is the parent's income, with no second corporate tax. The rest goes to the upper class where the branch is.
  - Nationalizing a branch pays its parent and costs 30 opinion with the parent's country. `company_branches_cut_off` is the wrapper for events: the branches become independent public companies. A failing parent's branches are sold to local investors.
  - Between countries at war, no money goes either way.
- **Lobbying (M17):** companies spend up to 4% of profit on it, which builds influence (0–100) that fades. Each funds an interest group and backs a law. The interest groups read `company_lobby_capitalists`, `company_lobby_landowners` and `company_lobby_foreign_interests` as points of institutional position. `law_lobbying@` changes nothing yet.
- **Monopolies (M17):** the government can give a company its industry in the country. Nobody else but the government can build there, its goods cost up to 25% more in the market, it pays the treasury 5% of its revenue there, and it grows complacent faster. Companies with enough influence ask for one (`economy.203`). The AI sometimes says yes, more often under laws that favor monopolies.
- **In one state** (Economy → States, 2026-12-23, player only so far) the government can also buy half of what local owners have of an industry, into a state company, and take down plants its companies own, with no refund. Its other controls there build, cancel, switch methods and search for deposits.
- **State categories** (Economy → States, 2026-12-25, player only so far): the government can move a state up to the next category, one step at a time (`state_category_upgrade_start`).
  - **It needs** enough people (20K for Sparse Rural, 150K Rural, 300K Dense Rural, 450K Sparse Urban, 600K Urban, 1M Dense Urban, 2M Metropolis, 4M Megalopolis), three quarters of its industry slots used, at most 85% of its transport in use, and a treasury that can pay a month of it. The government has to own and control the state, and its laws have to allow it to invest.
  - **It costs** services, wood, iron and tools, more for each category. They're bought from the market each month and count as construction spending. It takes 24 months, less with a better construction speed.
  - **It ends early** if the player stops it, the state changes hands, or something else raises the category. What was paid is lost.
  - The numbers are in `state_category_setup`. Focuses and events still raise a category for free with `increase_state_category`.
- **HOI4's own buildings** (Economy → States → Overview, 2026-12-25): governments can build infrastructure, air bases, anti-air and radar in a state they own and control, a level at a time (`state_building_start`). No one else builds them, so laws against government investment don't stop them.
  - **It costs** about what contracting civilian factories to build it would: £1M a month, the price of 10 contracted civilian factories, for as long as those would take. HOI4's cost of the building and its construction speed set how long. The money buys services, wood, iron and tools from the market, and counts as construction spending.
  - **It needs** the technology for the level, and a treasury that can pay a month of it. It ends early if the player stops it or the state changes hands, and what was paid is lost.
  - **The AI** builds infrastructure this way, one at a time, in the state with the fullest transport above 85%, when its surplus covers the bill and its treasury holds a year of them. Its air bases, anti-air and radar still come from HOI4's construction queue, which works for players too.
  - The numbers are in `state_building_setup`.
- **Building several levels at once** charges the starting cost for each of them (2026-12-23). Before, only the first was charged.

### Banking and finance [LIVE, M11]
- **One bank per country** holds reserves, capital, performing loans, banking confidence and an annual lending rate. Borrower records remain on states, sectors, companies, the pool and government creditors; the bank re-sums them. Domestic government bonds remain separate.
- **Base money** is one nominal stock per market. Startup seeds 12 months of real GDP at price level 1, with no treasury grant. A country's GDP share, times its own banking confidence /100, is the target for bank reserves. Reserves recover by 10% of the gap each month, but a run drains 50% of the gap. There are no explicit deposits or pop savings.
- **Credit capacity** is the smaller of reserves / reserve requirement and capital / capital requirement. The reserve requirement defaults to 20%, capital to 8%. Existing loans and approved household spending consume capacity. The initial bank capital is two months of country GDP. These are provisional coefficients for M14 balancing, not historical estimates.
- **Interest** starts with a 4% policy rate, adds a 4-point lending spread and up to 2 points for scarcity. Sector and company interest is in their accounts; pops pay from income. Actual interest received adds to bank capital; half goes to the capital state's upper class as dividends if the capital requirement is covered. All banks close after every country settles, so a creditor processed before its debtor still receives the same payment.
- **Investment credit:** the general pool has its own debt and interest. After companies, retained capital and cash have funded a tier, it may borrow for Good or Exceptional opportunities whose ROI clears the lending rate. It repays unused advances immediately. Debt is limited to six months of pool contributions; 25% of monthly contributions services principal before fresh investment. Investor confidence sets how much of that limit it uses (below).
- **Investor confidence** (`investment_confidence_modifier`, 100 is normal) decides what investors do with the money they have, where incentives decide how much they put in. It works on the general pool, sector capital and company treasuries alike.
  - Above 100 they borrow. The pool may use its debt limit in proportion, all of it from 120. Sectors and companies start projects with only part of the bills in hand and borrow the rest, down to the 25% investment cost at 120.
  - At 100 or below, nobody borrows to start anything: a project starts only when its investment cost and all of its bills are in hand.
  - Below 100 they also hold back a share of their money each month (90% at 50 or lower), keep a bigger reserve from dividends (from 10% of plant value up to 30%), and the pool repays its debt faster (from 25% of its income up to all of it). The money piles up, less gets built, and the savings are spent when confidence recovers.
  - Debt from operating losses, and bills for projects already under way, don't depend on it. The government's infrastructure fund doesn't either.
- **Defaults:** write-offs reduce performing loans and bank capital together. Companies liquidate through the existing insolvency process; sectors with debt above collateral restructure to half that collateral; a pool that loses contributions writes off debt above its limit; households default on debt above 24 months of after-tax income after an income collapse. These coefficients are provisional. Existing plants survive financial write-offs. Capital at or below zero triggers a banking crisis and stops new lending.
- **Bank status** (`bank_status`): Sound (4), Strained (3) once 75% of credit capacity is used, Distressed (2) at 90%, Critical (1) with nothing left to lend, Insolvent (0) with no capital. A run, where depositors want well over what the reserves hold taken out, also makes a bank Strained or Distressed.
- **Foreign government loans** are assets of the creditor country's bank. They use that bank's lending rate plus the borrower's debt/GDP risk premium (1-10 points: 1 plus 2 for each 100% of GDP). Interest reaches the creditor once per month; bankruptcy writes principal off against its capital. National interest and bankruptcy respect the debt switch, which is on.
- **Central-bank basics:** content can change the policy rate, mint base money, lend repayable emergency liquidity to a solvent bank, or recapitalise it from positive treasury cash. Minting is leader-only and gives the treasury the minted quantity / price level. Emergency lending creates base money without a treasury grant, and repayment retires it; it cannot repair insolvency. M12 adds monetary-law coefficients; M13 adds player controls and other financial laws.
- **Rescues:** the government can order an Emergency Loan (reserves) unless the central bank is independent, and can always Bail Out Banks from the treasury (capital, up to 1.5 times what current lending needs).
- **Independent central bank** (`law_independent_central_bank`): sets the base rate itself, heading for 4 plus yearly inflation in %, by at most 0.25 points a month. It lends to its banks when they turn Critical, and doesn't mint for the government or let it print.
- **Market changes:** a member carries its GDP share of base money and physical valuables. A whole market brings its entire stock. Joining converts base money at the destination/source price-level ratio; leaving inherits the old price level. Each country keeps its own bank and loans. M12 preserves monetary pressure when markets split or merge; see below.

### Money and currency [LIVE, M12; currency settlement checked in-game]
- **Units:** cash, wages and loans stay in real 1857 pounds. The explicit exception is the market's nominal `base_money` issuance counter. P starts at 1; later lending, defaults, GDP and issuance can change it.
- **Money demand:** at startup each issuer calibrates a multiplier D = (base money / P + performing bank loans) / monthly market GDP. Commitments are not money. The target ratio is (base money / P + performing loans) / (GDP × D). Each month P changes by 10% of the ratio's distance from 1, capped at ±5%, with a 0.1% dead band. P stays between 0.01 and 100; zero GDP holds it unchanged. Ordinary growth does not recalibrate D.
- **Inflation:** before banks and countries settle, real financial stocks multiply by old P / new P: treasury (including negative balances), domestic principal, bank reserves/capital/assistance, all investment cash and construction reserves, sector/company/pop debt, company cash and unpaid obligations, and wages. Pending cash payments and dividends are revalued consistently; physical goods, plants, ownership and historical statistics are not. Wages then receive their usual labour adjustment. Banks rebuild loan totals from the records. Pop debt follows the state's owner's currency, wages its controller's.
- **Foreign loans:** the borrower keeps a liability in its real units; the creditor keeps an asset in its own real units. The creditor's inflation erodes the asset. The borrower owes that asset × creditor exchange rate / borrower exchange rate. Interest, repayment, default and inheritance convert at this boundary. Domestic inflation alone does not shrink foreign principal.
- **Reserves:** each market starts with the gold its currency law needs behind its coins, or what a stable exchange rate needs if that's more. A country's history can set another amount with `starting_gold_months` (months of its market's GDP). Last month's mined valuables automatically add physical reserves, without a treasury bill or minting revenue. Valuables remain ordinary goods too; this is an intentional abstraction. Their former fixed price and trade ban are removed. Export receipts minus import payments, at actual external prices before tariffs and shipping, also settle into reserves at the actual valuables price. Reserves stop at zero; any shortfall is recorded, without inventing another debt system.
- **Exchange rates:** higher means stronger. Reserve adequacy is reserves' actual value / three months of market GDP. The target is 1 + law sensitivity × (adequacy − 1) / (adequacy + 1), with adequacy capped at 10. Rates start at 1 and close 10% of the gap monthly. Trade converts actual and target world prices by eligible foreign markets' GDP-weighted exchange rate / own rate; no inflation multiplier is applied to goods prices.
- **Laws:** the issuer's monetary law sets backing, issuance effectiveness and exchange sensitivity. Absent/no-standard defaults are 0, 1 and 0.25; hard commodity laws require backing and permit less issuance, fiat has no backing requirement and sensitivity 0.10. Exact provisional values are in the M12 milestone. A pegged law currently supplies coefficients, not a bilateral peg control. Emergency liquidity retains M11's collateral rules.
- **Minting:** five levels, 0/1/3/5/10% of the market's coins a year (`global.currency_minting_rates`), paid monthly to the market leader's treasury and counted in Other Revenue. The law's effectiveness and gold backing still limit it.
- **Print Money / Suspend Gold / Devalue** (one button, named after the monetary law): once a year, prints a tenth of the coins at once. The currency loses 10% of its strength (20% if pegged) and every bank in the market 10 points of confidence, up to 60 under a full gold standard. For 12 months minting needs no gold and the law doesn't scale it.
- **Buying gold:** the market leader can spend treasury money on reserves, which strengthens the currency.
- **Stability:** each 1% of yearly inflation above 4% costs 1 percentage point, capped at 20; it goes away as inflation falls. Deflation adds no penalty.
- **Market changes:** a leaver inherits P and the exchange rate. Joining converts nominal base money at the price-level ratio; physical reserves move unchanged. Real cash is not haircut by membership itself. D is rebased to preserve the real-money-weighted monetary pressure of the old currencies. Foreign liabilities are revalued at the new relative exchange rates.
- **When a state changes owner** (2027-01-01) it takes its share by GDP of the old market's money, gold and bank reserves along (`money_states_move`), and a new country starts with its old owner's prices (`money_country_setup`). Before, a country that lost half its land kept all its money and got severe inflation.

### Economic crises [LIVE, M14]
One system for every panic, from 1857 to the Great Depression (ECONOMIC CRISES, `_economy_banking.txt`). Numbers are defaults.
- **Weaknesses** (`crisis_stress`, 0–100) come from four things: shares above what companies are worth, banks close to their lending limits, bad debts over the last year, and too little gold or too much government debt. The biggest counts in full, the others at 35%.
- **Shocks** (0–100) come from a stock market crash, failed banks, weaknesses above 60 (0.5% a month for each point above), another country's crisis, or content (`economic_crisis_shock`). **Severity = shock × (30% + 70% × weaknesses)**, less where most people live off their own land. Under 15, nothing starts. A second blow adds a quarter of the smaller one.
- **What it does:** each point of severity costs 0.5 investor confidence, 0.4 banking confidence, 0.15 consumer confidence and 0.1 points of stability, and adds 0.05 points of interest for the four months of panic (a quarter of it later). Share prices fall. Where people owe six months of income or more, industries cut up to 15% of their work (`crisis_local`). Everything else follows from the economy: less spending and building, losses, unemployment, bad debts.
- **How it ends:** after the panic it loses 3–12% of its severity a month, more in a sound economy, and 2 points more while gold payments are suspended. It's over below 5, and the next can't start by itself for three years.
- **Spreading:** once, a month after it begins, by loans, branches, trade and shared markets. A shock from abroad gets 60% through to a sound economy.
- **Manias** (`economy_mania_start`): for some months investors borrow more and share prices rise. That's what a crisis grows from.
- **Answers:** bank bailouts and suspending gold on the Finance tab, borrowing on the Budget tab, and two decisions for every country in a crisis: Protection from Bankruptcy (reorganizing is quicker and hurts less, for 0.2% of GDP) and Temporary Tax Relief (a fifth less tax).
- **The Panic of 1857:** the USA starts with a mania, a share bubble, thin banks, indebted railways and companies, and households in New York and the Northwest that owe two to eight months of income. An event on 5 September 1857 shakes it (shock 70). In the simulator US GDP falls 9.8% below where it would have been after ten months, unemployment peaks at 9.5%, and most of it is made up during 1859 and 1860. Britain's crisis (22 of 100) starts in November and costs 3.7%. That's without the US focuses, which the simulator doesn't run and which soften it. Some 70 countries have a mild crisis.

### Projects [OFF: nothing starts one]
Projects are country-level works, such as work programmes, with a goods bill and a build speed. Each month a project buys as many goods as it can toward its bill, and when it finishes it fires an effect. Content uses them for reforms and public works.

### Economic cycle [LIVE since 2027-01-01]
Seven situations from Free Fall to Economic Boom, each with its own modifiers (confidence, research, stability, coalition support). `check_economic_cycle`, monthly from the second year, or from a crisis before that.
- **Growth** is the GDP of the country's states at constant prices (over the market's `price_index`), against the trend of those same states over about two years. So inflation and land won or lost don't count. `economic_growth` is in percent a year.
- **Steps:** above 8% a boom, above 5% fast growth, above 0.5% steady growth, above -2% stagnation, above -7% a recession, above -12% a depression, and below that free fall. It moves one step at a time, with at least 6 months before a step up and 3 before one down.
- **An economic crisis drags it down:** to stagnation at best above severity 10, a recession above 30 and a depression above 80, one step a month.
- **Content** moves it with `improve_economic_situation`, `worsen_economic_situation` and `set_economic_situation`. That lasts for those months, and then growth takes over again.
- A boom gives +15 investor confidence. It was +30, which fed share bubbles until every exchange crashed.

## 6. Feedback loops to know

- **Price-employment swing (destabilising, much reduced by M01).** A shortage squares into a price spike, the producers' margins jump, they hire up to 20 points in one month, supply overshoots, the price crashes, and they fire. Revenue uses last month's price and hiring uses last month's profit, so the delays amplify the swing. On the test bed, most of the swing turned out to come from the trade AI toggling routes on and off every other week, which M01 fixed. Gradual prices damp the rest. Over 60 simulated months, ENG's GDP now settles instead of swinging ±5% a month, although on the stripped map many goods also sit still at their price cap. M04's target utilisation moves at most 5 points a month, where the old per-industry targets jumped up to 20: on the test bed the largest monthly swing in London's consumer goods output fell from 11 to 4 points.
- **Wage-labour loop (stabilising).** Tight labour raises wages, which squeezes margins, which slows hiring. Wages are sticky downward, so a slump shows up as unemployment first, and wages fall later.
- **Bankruptcy spiral.** Debt grows faster than GDP, bankruptcy follows, stability crashes, which cuts productivity and confidence, pops cut their spending, real incomes fall, and GDP falls further.
- **Infrastructure loop.** Growth raises transport demand, Infrastructure Efficiency falls, and railways and ports earn more. Railways in a state that's short run harder, and investors build more where the state's industries gain enough from it. The infrastructure fund covers what they leave.
- **Investment loop (stabilising, M09).** A sector working above 80% of its capacity, at a good return, builds more. The new capacity lowers its price and margins, its utilisation falls, and it stops building. Sector debt can make a sector overbuild for a while, until its borrowing limit pauses it. Since M10, building also stops once the market's headroom is used up, before the new capacity pushes the price below base.

## 7. Current state (December 2026)

- **The 1857 map is rebuilt (M14).** It was stripped to subsistence farming while the systems were redesigned. Since 2026-12-31 every country is built from its own figures. 329 companies of 1857 own plants in it, and new railways with too little to carry have grants, which stand for the interest their governments guaranteed. Poor countries start simple on purpose. Each state's economy is one marked block in its history file. HOI4's factories are offmap and follow the Manufacturing Base, and countries that would have far fewer or far more military factories or dockyards than the old map start with a bonus or a penalty. In the simulator, in the base currency, Britain makes £732M a year after the first month and £774M after five years, the USA £771M and £871M, China £844M and £814M, France £541M and £553M, and India with its princes £546M and £517M, because food gets cheaper and the princes' own money loses value. The world stays steady for eight years. Britain's start was checked in a save. The rest isn't checked in-game yet.
- **Startup:** goods start at their base prices, which the map is balanced around. Two settling rounds then match incomes, purchases and dividends to each other before the first month.
- **The plan, decided November 2026: redesign first, balance last.** The economy is being rebuilt to a new design (section 8) in a series of milestones. That last part, M14, is built. Strat's in-game checks and the sheet's method values are what's left of it.
- **On:** national debt since 2026-12-31 and the economic cycle since 2027-01-01. Banking is live (M11): pops, sectors, companies and the general pool borrow with interest and credit limits.
- **Recently done:** bonds, insolvency laws and government borrowing (2027-01-01, simulator-tested, not yet checked in-game), fixes after the first playtests of the 1857 map (2027-01-01, simulator-tested, not yet checked in-game: decisions.md, last section), the 1857 map of every other country (2026-12-31, simulator-tested, not yet checked in-game), economic crises and the Panic of 1857 (2026-12-31, simulator-tested, not yet checked in-game), the 1857 map of the USA, India and the colonies, with debts, gold reserves and companies, the first stage of the map, budgets balanced against history before M14 (2026-12-31, simulator-tested, not yet checked in-game), tribal countries take part in the economy, slaves' resistance and what slavery does to education, migration and politics, Colonial Slavery without trade between countries, patrols against the slave trade and demands to end it (Q206), related accepted cultures blending together, enslavement and the slave trade, within and between countries (Q199–Q208, simulator-tested, not yet checked in-game), slavery inside a country, with Free States, upkeep, idle land, emancipation and bargaining power (Q199–Q208, simulator-tested, not yet checked in-game), migration within a country and abroad, migration laws, homelands and assimilation (simulator-tested, not yet checked in-game), births, deaths and famine (Q177, checked against a September 1857 save), homes, land prices and forests (Q163–Q176, simulator-tested, not yet checked in-game), the economy follows ownership, with occupied states cut off, Tribal pops, education and qualifications by class, and the Budget tab's spending controls (simulator-tested, not yet checked in-game), Economy → Global, a view of the whole world's economy, simulator-tested and not yet checked in-game, Economy → States with buying out and downsizing, development programs (M18), simulator-tested and not yet checked in-game, foreign branches, lobbying and monopolies (M17), simulator-tested and not yet checked in-game, shares, a stock exchange per market and reorganization (M15), companies' behavior, complacency, departments, research and mergers (M16), both simulator-tested and not yet checked in-game, money, inflation, commodity reserves and exchange rates (M12; currency settlement checked in-game), companies with their own accounts, bonuses on their own slices, investment, debt and failure, founded by incorporating profitable plants, and two at startup (M10), investment from sector capital and a general pool, in ROI tiers, with construction bills, sector debt and the government's development fund and infrastructure lines (M09), the Manufacturing Base, with HOI4's factories offmap and contracted by the state, and military resources at a tenth of a good, shared out by the mobilisation law (M08), a cap on transport supply from population, and a shipping price that follows use, which ports are paid (M07), deposits as state history data (potential, known and worked, with quality), prospecting that only finds what history put there, and RGOs for natural resources only (M06), land quality, crop eligibility and a carrying capacity for subsistence, with peasants paying base prices for what they grow (M05), national sectors with a PM/AM cache, profit tax, retained capital, dividends by size, target utilisation and capacity decay, with no per-good figures kept by states (M04, in progress: the UI rework remains), wealth, spending toward a target, pop debt and middle-class investment (M03), five pop classes with qualifications, slaves, bureaucrats and active manpower (M02), gradual prices (M01), generated PMs, Infrastructure Efficiency, floating wages, maintenance costs, incentives.
- **Testing:** a headless simulator called redux-eco-sim runs the mod's real economy scripts outside the game. It matched in-game British GDP to within about 0.5% at startup and after one month, so it's trusted for fast experiments. In-game testing is slow.

### Known problems
Problems that mention the stripped map or the test bed were measured before M14 and need another look on the rebuilt one.
1. Price-employment oscillation (section 6): much reduced by M01 and M04. On the test bed every sector is profitable enough to sit at 100% utilisation, so the controller hasn't been tested against a real slump.
9. The market screen's per-state lists are empty: M04 dropped per-good state figures. Each country lists its sectors' biggest states (`sector_states@`) for the UI rework.
2. Wherever jobs are filled exactly, which startup does everywhere, utilisation sits at 1.0, just above the stable band, so the wage rises 0.5% a month (London +33% over five years on the test bed).
3. Most slaves work idle farmland, because the stripped map has few plantations for them.
4. Budgets were balanced against 1850s history on 2026-12-31, for countries at their real GDP. The stripped map has a tenth of Britain's, so big armies, navies and wages set for the real economy still outrun revenue there: about 80 of 302 countries lose over 1% of GDP a month after a year, Britain 17% and Denmark 21%. Revisit during and after M14.
5. Railways lose money on the test bed: the population baseline covers all of the stripped map's transport demand, so they're paid the floor rate. Under the old 1857 map they were paid little in hubs too. Sizing them is M14's job.
6. Many late automation upgrades are pointless: once an AM's labour cut hits zero, the extra input cost remains.
7. Urban centres grow fastest on the test bed (2 to 7 levels in five years, and 10 before M10's market headroom), because their margin is about 85%: a balance question for M14. Since Q126, money waits until it can build a sizeable project, but a whole expansion of a small plant can still be 0.1–0.2 levels, and a sector that has waited ten months accepts 0.1 levels again. A country that runs out of opportunities piles up its pool (the USA's holds about £32M by month 60).
8. **Most goods sit at their price cap** on the stripped map. Military upkeep and the missing industry pin wood, fiber, iron, textiles, services, chemicals, machinery, consumer goods and coal. Peasants, about 98% of ENG's market, left wealth 1 in M05 once they stopped paying market prices for what they grow: by month 60 ENG's are at 5.3, India's at 2.0. Their extra demand puts food at about 2.8× base.
10. **Paid-out capital raises GDP:** since companies and sectors pay out their surplus capital, and the market headroom keeps urban centres from flooding services, Britain's GDP over the fifth year is about 13% above M09's, with most sectors smaller. A balance question for M14. The USA's general pool still piles up (about £31M by month 60): Q150 left it alone.

## 8. Where it's heading [PLANNED]

The target design is `documentation/Planning/economy_rework/EOANB_Redux_Economy_Redesign_Updated.md`, built in milestones listed in that folder's `00_README.md`. Strat's design decisions are in `decisions.md` there (Q1–Q72, all answered on 2026-11-12). In short:

- **Country-sectors decide; state-industries are where it physically happens.** Each country keeps one record per sector (capacity, a target utilisation, output, profit, retained capital). Each method's economics are cached once a month as high up as possible: per market at that market's prices, with country modifiers on top. States add only local wages, Infrastructure Efficiency and modifiers. Each industry keeps one PM/AM pair. Company bonuses are applied once, nationally, to each owner's slice. A national target utilisation replaces each industry's own hiring decision, with a small local adjustment. Industry size becomes a floating number, and chronically unprofitable capacity slowly decays.
- **Gradual prices** (built in M01, see section 3). Supply and demand set a target price, and the actual price moves toward it once a month, slowly for small gaps and fast for big ones. Trade stays weekly so military production gets its resources. Prices move fastest, utilisation and employment slower, and capacity slowest.
- **Six pop classes** (built in M02, see section 3, with Tribal pops since 2026-12-28): Tribal pops, slaves, peasants, working class, middle class and upper class, with one floating wage per state. Unemployment is the gap between a class's labour pool and its jobs. Qualifications limit how fast pops move up, as a major barrier to industrialisation. Bureaucratic jobs come from bureaucratic strain and are paid by the government. Active manpower (fielded and training) is taken out of the civilian pools. Wealth (built in M03, see section 3) keeps the old SoL baskets. Pops hold no savings: they spend toward a target set by consumer confidence, and overspending becomes debt, owed to the bank from M11.
- **Land and resources as state data.** Arable land, land quality and crop eligibility are set in history, with the population formula kept as a fallback for land until every state has it. Subsistence follows a carrying capacity with half returns beyond it, and pays rent to the upper class (built in M05, see section 3). Deposits are potential, known and worked, with quality kept separate from quantity (built in M06, see section 3).
- **Manufacturing Base** (built in M08, see section 5): HOI4's civilian and military factories and dockyards are offmap buildings, a contracted share of the country's manufacturing industries, split by type, at a cost per factory. Later the contracts may take their output from civilian use (Q32's option (b)).
- **Companies** are national accounting entities layered over state industries through ownership shares, competing on productivity, methods and leverage.
- **Finance as the source of booms and busts.** One bank per country holds reserves, loans and capital. Reserves come from base money × banking confidence. Sectors, companies and pops borrow. Credit is capped by both reserves and capital, defaults destroy bank capital, and credit then contracts. The real economy should otherwise settle toward equilibrium.
- **Money and currency (M12 implemented).** Accounts stay real (1857 pounds); base money is the explicit nominal issuance counter. One currency per market, and the price level concerns only money in circulation: P × Y = M × V. Inflation erodes stored money, loans and wages. Commodity reserves in valuables, fed by the trade balance, set a damped exchange-rate scalar. Monetary laws change coefficients, not formulas.
- **Players act nationally.** Laws decide which controls a country has and who sets the targets. They come from the politics rework's law set (`_internal_politics_tokens.txt`): economic system, monetary system, financial system and others. Laws act on the economy only through modifiers, with yes/no modifiers for switches.

## 9. Design principles

These are Strat's, stated or shown in past decisions:
1. **Simulate causes, not outcomes.** Keep the causal chain (jobs, wages, prices, profit, capital) and let results emerge.
2. **Don't predict feedback the simulation will resolve by itself.** No solvers, no forecasting of future prices, no allocation step so that two industries can't count the same workers. Let the market correct it next month.
3. **Simple beats clever.** Fewer moving parts. Set a value directly rather than adding a tracking variable and a lookup table. Other modders have to be able to read it.
4. **Performance is a design constraint, not an afterthought** (see section 10).
5. **History is a guide; game balance wins.** Historical figures set scale and shape, not exact targets. When history and balance disagree, check who else uses the value and how a player could exploit it. Round numbers and leave margin.
6. **Approximate but stable signals beat precise but noisy ones.**
7. **Uneven development is the point.** Colonies running old methods, capital stuck in place, infrastructure gaps, landed against industrial wealth.
8. **Recompute and advance stay separate.** Derived values are recomputed from scratch each month; only a few explicit steps move state forward in time. That keeps the tick safe to reorder and test.
9. **Content goes through the API.** Events and focuses use the documented effects, never the internals.

## 10. Limits of HOI4 scripting that shape what's feasible

- **Speed.** All of it runs in an interpreted script. A world tick takes seconds and the weekly trade tick alone takes about 3 seconds. Anything that loops over states × industries × goods every month is expensive, and a new idea's per-tick cost is often what decides it.
- **Save size.** Every stored variable persists in the save, and saves already take minutes to load. An idea that adds a variable per industry per state per good is costly even if it's cheap to compute.
- **Numbers.** Fixed-point decimals with limited precision. Multiplication and division truncate, and very large products overflow (around a billion). There are no real floats or big integers.
- **No engine help.** Every economic decision the AI makes (hiring, trade, budget, investment, upgrades) has to be scripted. If a mechanic needs a decision, someone has to write the AI for it.
- **Silent failures.** A broken formula usually just reads 0, with no error. Complex formulas are risky and need testing in the simulator.
- **A coarse clock.** Monthly ticks, weekly trade. Everything reacts with at least a month's delay.
- **A limited UI.** Anything the player sees has to be precomputed into variables, and the screens are hand-built.
- **Players and multiplayer.** The player can exploit anything they control. Mechanics have to be fair between player and AI, and robust in multiplayer.

## 11. How to pitch an idea

A good proposal for this economy:
- names the problem it solves and the loop it hooks into (section 4);
- traces the causal chain, including second-order effects on prices, wages and employment;
- says what new state it needs to store and how often it runs, and prefers existing levers (modifiers, method data, wages, prices, budget lines) over new variables;
- explains how AI countries will use it, not just players;
- lists its tuning knobs and what values are safe;
- says whether it depends on a system that's off or only planned (future currency controls);
- avoids global optimisation, forecasting and per-tick searches over everything.

If you're unsure whether something exists or is switched on, say so and ask, rather than assuming.

## 12. Glossary

| Term | Meaning |
|---|---|
| Size / level | How big one industry in one state is |
| PM | Production method: the recipe an industry uses |
| AM | Automation method: a labour-saving layer on top of the PM |
| Wrk / Mid | Working- and middle-class job shares in method data |
| Manufacturing Base | The size of a country's manufacturing industries plus content's bonuses. The state contracts its mobilisation law's share of it, and HOI4's offmap factories move toward that target month by month (M08) |
| Mobilisation share | The share of a country's resources the production screen gets, set by its economic mobilisation law (M08) |
| Target utilisation | A sector's national hiring decision, 10–100% of its jobs, which each state-industry shifts by up to 5 points (M04). It replaced each industry's employment target |
| Profitability | Profit ÷ revenue (the margin) |
| Qualifications | How many of a class in a state are qualified for middle- and upper-class work. Moves up need them |
| Access | How literate or schooled a class can become under the country's laws, technologies, funding and its own wealth |
| Occupied state | One its owner has lost to an enemy. It stays in the owner's economy at half output |
| Administrative capacity | Filled ÷ required bureaucratic jobs. It scales tax collection |
| Active manpower | Soldiers in the field or in training, taken out of the civilian classes |
| Productivity | Value added per worker; used for comparisons and AI choices |
| RGO | Resource extraction industry, sized by the worked part of its known deposit |
| Subsistence | Peasant farming on leftover arable land, mostly outside the market |
| Base wage | A state's reference wage. Classes earn multiples of it |
| Wealth | 1–200, called standard of living (SoL) until M03. It sets the size and contents of a pop's basket |
| Consumer confidence | Sets a pop's target spending as a multiple of its income after investment. Above 1, pops borrow |
| Investor confidence | Whether investors borrow to build (above 100) or repay debt and save (below) |
| Incentives | The long-term property-rights mood that drives investment appetite |
| Market leader | The country whose market others belong to. It sets prices for all of them |
| Infrastructure Efficiency | A state's transport supply against demand. It scales throughput |
| Investment fund | The general investment pool: pops' investment, a share of retained earnings and whole-economy development programs (M09, M18) |
| ROI tier | An investment opportunity's rank: Exceptional, Good, Fair or Marginal, by a year's profit over its full cost |
| Debt level | Debt against annual GDP. About 200% triggers bankruptcy |
| Money scale | 1,000 units = £1M, per month |

M11 in-game validation started on 2026-11-17 with startup and June 1 saves. The new bank modifier token is now explicitly synchronised; all 13 in-game finance assertions pass. June GDP and bank loans match the simulator within 0.6% and 0.2% respectively, and the loan ledger reconciles exactly. The reserve difference follows different confidence inputs (42.9908 in-game versus 39.33 in the simulator); the monthly reserve formula matches within one raw unit. July's British interest receipts, dividends, retained capital and net loan movements reconcile exactly. An in-game owner probe confirms every active bank and the world total match authoritative household debt exactly. Binary saves retain stale variables for inactive countries, which must be excluded from world audits. The M11 in-game smoke test is complete.

M12 in-game check (2026-11-17): fresh startup save and autosave dated June 17, with `global.month = 2`, were compared with `world_1857_eng` at months 0 and 2. `game.log` records `finance_tests` as 18 passed, 0 failed (the user reported 19). No `_economy_banking.txt` or `_economy_market.txt` load errors appear in `error.log`; pre-existing `_internal_politics_effects.txt` math errors remain. Startup ENG P = 1, demand multiplier = 12, exchange = 1, GDP 5,652.715 vs sim 5,679.559. At tick 2 ENG P = 1.00069 vs 1.00073, exchange = 0.95250 in both, GDP 6,185.872 vs 6,239.723 (-0.863%); ENG bank loans 8,198.387 vs 8,099.337 (+1.223%), and borrower-category sums reconcile exactly. USA P = 1.05 in both, exchange 1.00962 vs 1.00983, reserves 10,227.355 vs 10,042.150; USA GDP 9,738.566 vs 9,191.891 (+5.95%) and pool debt 18,162.399 vs 12,483.552 (+45.49%) need investigation. FRA P = 1.00107 vs 1.00120, exchange 0.95250 in both. The saves do not include a first-month snapshot: keep in-game completion pending until one is available and the US divergence is understood. The US uses scripted startup test industries, so inspect state/order and investment first, not currency assumptions. Extracted files: `redux-eco-sim/runs/m12_start_ingame.json`, `m12_june_ingame.json`, `m12_start_sim.json`, `m12_july_sim.json`.

M12 June follow-up (2026-11-17): the fresh first-tick save confirms ENG GDP/loans within 0.27% of the simulator and exact P/exchange parity. Currency settlement is verified in-game: `redux-eco-sim/tools/analyze_m12_ingame.py` passes 688 checks of bank categories, currency formulas and capital erosion/interest. The second-tick US investment discrepancy exposed a fixed-point minimum-admission edge: 0.99999 funded levels could wait against a 1.0 minimum. `investment_try_expansion` now tolerates 0.0001 levels in admission, while charging/building only actual funding; its regression passes. Post-fix 60-month references are `m12_rounding_final`, `m12_rounding_mint`, `m12_rounding_deficit`. The supplied saves predate this small investment fix. Remaining US GDP differences follow observed food-price/trade and engine military-resource inputs, not a demonstrated M12 currency formula failure; details and limits are in the M12 milestone.


## M13 budget and government — 2026-11-18

The Budget button in the existing economy window opens independent VL/L/M/H/VH controls, with goods selection, per-good tariffs, sector subsidies, utilisation overrides and monetary controls. Laws supply additive lower/upper endpoint deltas for costs and benefits; the five buttons interpolate at 0/.25/.5/.75/1. Taxation-level laws independently multiply taxes by .25/.5/1/2/3. PP upkeep is ongoing and convex, with larger weights on taxes. Back preserves access to the original factory-contract and debt screens.

Income tax combines separate rates for the four free classes, poll taxes and marginal bands based on a cached national average (1× and 3× thresholds). Assets use land, wealth/property, peasant-yield and net private capital components. Slaves are untaxed. Corporate tax applies to positive generic-sector and company profits without double-counting company holdings. Sales tax uses cached financed household quantities times actual prices for selected goods, excluding home production. Import/export tariff adjustments are per good and affect both actual trade and the trade AI.

Population and market aggregation cache tax bases and purchased quantities. Government construction bills are cached once per month too; tax/button changes no longer scan states. `budget_update` is a forecast. Monthly `government_budget_commit` records actual deductions and queued transfers, preserving the one-tick financial lag; `government_primary_balance_due` settles next tick less fresh debt interest. Committed grants and development funding have matching recipients and revalue with M12 inflation. Repeated UI refreshes do not pay grants or change committed cash.

Spending has separate cost and effect bounds, with additional endpoints for individual benefits. Bureaucracy recruits against independent administrative demand, including public-programme strain. Education scales what each class can learn and speeds up qualifications; healthcare applies population growth. Welfare reaches peasants/workers, patronage upper-class households, and sector/transport subsidies both generic owners and companies. Public works has its own cost and speeds engine buildings and industries. Government construction funding scales both progress and bills. Operations, procurement, maintenance, personnel, intelligence and research have their corresponding readiness/production/reliability/morale/intelligence/research effects.

The [M13 milestone](Planning/economy_rework/milestones/M13_government_and_laws.md) records formulas, provisional coefficients, wrappers and verification. Asset allocation is a proxy until M15. Daily combat sampling, stockpile decay and disease integration remain deferred. Engine population growth and GUI layout require in-game verification; the simulator does not prove either. The debt-off default and stripped history remain in place until M14.
# M13 AI follow-up (2026-11-18)

Deficit responses raise all four tax adjustments, including asset tax, within their existing law bounds. Asset taxation still yields zero without a nonzero law/modifier rate. The 60-month M13 release runs predate this small controller correction; universal AI solvency and in-game validation remain outstanding.

# Audit fixes (2026-12-21)

Simulator-tested; the in-game check is outstanding. Besides the changes described above: the trade AI's military minimum now adds to imports instead of being skipped, tariff corruption comes out of revenue, a state's yearly GDP growth reads the month 12 ago, the world's GDP is the sum of its markets', a sector with a government target of 0 really idles, and empty pop classes no longer keep old figures. The optimisation pass cut 25–28% of the script work per month without changing results.



### M13 control repair (2026-11-18)

Strat's WIP UI is `economy_window_container` / `budget_container` (scripted GUIs `economy_window` and `budget_window`); never rename or hide them. M13's temporary panel was deleted on 2026-12-28 (Q161): the Budget tab has its controls, and Macro the rest. Never put math expressions in scripted GUI buttons: earlier errors in `economy_and_demographics.txt` zeroed them. Tariff changes refresh rates, then trade, then the budget quote. `redux-eco-sim/tools/test_budget_tab.py` runs the actual button bodies.

Legacy national tariff readouts and sliders show the unweighted mean of effective per-good rates, labelled in their tooltips. Their buttons still move every good one level and now refresh trade before quoting revenue. This is a display compatibility bridge, not a return to national flat tariffs.
