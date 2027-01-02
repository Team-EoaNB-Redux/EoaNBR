# Design decisions

Questions raised against the new spec, [EOANB_Redux_Economy_Redesign_Updated.md](EOANB_Redux_Economy_Redesign_Updated.md) ("the spec"), before implementation starts. Each one says why it matters, gives the options, and recommends one.

When Strat answers, write the answer under the question, mark it **Decided** with the date, and update the milestone file it belongs to. The tuning values the spec leaves to testing (§34) aren't asked here: they get settled in the milestone that builds them.

**Status:** Strat answered Q1–Q54 on 2026-11-12. Where an answer differs from the recommendation, it says "Not as recommended". The answers raised follow-up questions Q55–Q68, which Strat also answered on 2026-11-12. Those raised Q69–Q72, also answered the same day. M02's code reading raised Q73–Q80, and M03's raised Q81–Q84. Strat answered all of them on 2026-11-12. M04's raised Q85–Q91, answered on 2026-11-13. M05's raised Q92–Q95, answered on 2026-11-14. M06's raised Q96–Q101, answered on 2026-11-14. M07's raised Q102–Q105, answered on 2026-11-14. M08's raised Q106–Q113, answered on 2026-11-14. Strat's playtest of M08 raised Q114–Q116, answered the same day. M09's brief and code reading raised Q117–Q124, and its first simulator run Q125, all answered on 2026-11-14. Strat's playtest raised Q126, answered on 2026-11-15. M10's code reading and Strat's company design document raised Q127–Q143 on 2026-11-16, answered the same day, and the answers raised Q144–Q146, also answered that day. Strat's in-game test of M10 raised Q147–Q150, and their first run Q151, all answered the same day.

---

## Process and test bed (M00)

**Q1. Milestone order.** Proposed order: test bed, prices, pops and labour, wealth and demand, national sectors, land, resources, infrastructure, industrial capacity, investment, companies, banking, currency, government and laws, startup balance. The main alternative is national sectors before pops.
*Recommend:* pops first. Every later system employs and pays by class. Writing the sector layer against ten pop types and then rewriting it for five would do that work twice. Halving the pop types is also the cheapest performance win in the spec (§23).

> **Decided 2026-11-12:** pops first.

**Q2. Debt in other countries.** ENG's starting debt is off, but the others' debt and spending were sized for the old GDPs. On the stripped map the Netherlands (`debt_level` 96) went bankrupt in month 1, and MNC and BRE within the year. After the PM retune, FRA, RUS, SWE and SPR all ran treasuries below −50K. Their bankruptcies reach ENG through the shared world market.
- (a) Comment out every country's starting debt, as was done for ENG.
- (b) Add one global switch that turns off interest and bankruptcy while the rework runs.
- (c) Live with it.

*Recommend:* (b). It's one line to turn back on in M14, and it also covers deficits that build up during testing.

> **Decided 2026-11-12:** one switch. It can turn off interest and bankruptcy, skip debt initialisation, or set debt to zero after init, whichever is simplest. It's turned back on in M14.

**Q3. Test industries in a subsistence world.** Outside the test industries, the whole world is subsistence farming. World prices for manufactured goods will sit at the 4× cap, so ENG will export everything it makes at high prices.
*Recommend:* accept that, since we're testing mechanics. Put the test industries in a marked block (`# >>> rework test industries` / `# <<<`) in about five British states, so they're easy to find and remove in M14. M00 has a proposed list.

> **Decided 2026-11-12:** as recommended. That was the plan.

**Q4. Replace or gate?** Old systems can be deleted when their replacements land, or kept behind flags, as investment is now.
*Recommend:* delete them: the old investment files, the buckets prototype, the old bank, the old pop types and downsizing. Git keeps the history, and simulator baselines give the A/B comparison.

> **Decided 2026-11-12:** delete them. Old files clutter the mod and confuse coding agents, and git keeps the history.

**Q5. Simulator edits.** Some milestones will need small changes to `redux-eco-sim`: scenario files, `save_inputs_1857.txt`, and tools that name `token:laborers` and the like. It's a separate repo.
*Recommend:* milestone work may edit it, committed separately there.

> **Decided 2026-11-12:** edit it freely during the rework. Strat commits those changes later.

---

## Prices (M01)

**Q6. Target price and how fast the price moves.** The proposal is to keep today's formula, base × (D/S)² clamped to 0.25–4× base, as the *target* price. The actual price then moves toward the target each tick at a rate that grows with the gap, with a small dead band where it doesn't move at all.
*Recommend:* yes. The exact rate curve is a §34 tuning value.

> **Decided 2026-11-12:** yes.

**Q7. Which tick moves prices.** Prices are now recomputed weekly, alongside trade. The weekly trade tick costs about 3 seconds.
*Recommend:* move prices once a month. Once prices are gradual, consider moving trade to monthly as well: weekly trade looks like it exists to let trade settle against prices that snap. Is there another reason trade is weekly?

> **Decided 2026-11-12:** prices move monthly, but trade stays weekly. Trade is weekly because of HOI4 military factories: waiting a month for the resources they need would feel bad, while a week is fine. Moving prices on the monthly tick is fine, since that's when money actually changes hands. Resource supply is what needs the weekly tick. Follow-up: Q56.

---

## Pops and labour (M02)

**Q8. Mapping the old pop types.** Laborers become working class, and workers, professionals and specialists become middle class. Capitalists and landowners become upper class. Bureaucrats become middle-class government jobs (Q13), and soldiers become active manpower (Q14). The sheet's Wrk and Mid columns map to working and middle class with no change. Should the new classes get new tokens (`token:working_class` and so on), or reuse old ones (laborers for working class)?
*Recommend:* this mapping, with new tokens. Reused names would mislead every later reader. Pop tokens appear outside the economy scripts only in economy localisation, scripted localisation and the getters, so the rename is cheap.

> **Decided 2026-11-12:** this mapping, with new tokens. The soldier and bureaucrat pop types can simply be removed, since nothing uses them now. Bureaucratic jobs (Q13) and active manpower (Q14) take their place.

**Q9. One wage or two per state.** Each state now has one floating `base_wage`, with fixed multiples: laborers 2×, workers 4×. With a single wage, a middle-class shortage raises working-class wages too. The spec, though, has PMs and AMs shifting demand between the classes (§5, §27).
*Recommend:* two floating wages per state, one per class, each driven by its own utilisation and seeded at today's 1 : 2 ratio. It adds one variable per state.

> **Decided 2026-11-12:** not as recommended. Keep one floating wage per state, with fixed multiples per class. Two wages may come later, but the current system works fine.

**Q10. Moving between classes.** Today `pops_convert` moves pops toward open jobs. Peasants become laborers at a rate limited by arable land, and the literacy and education caps sit at 100%. The spec doesn't say how classes change.
*Recommend:* keep moves driven by jobs. Cap working → middle by a qualification rate, tied to education later. Middle → working happens on unemployment, and working → peasant when wages fall below subsistence. Total population must still never change in this step.

> **Decided 2026-11-12:** yes. Qualifications cap the moves between classes, and they should be a major barrier to industrialisation. They were partway through being reworked when the economy was stripped. Follow-up: Q57.

**Q11. Where the upper class lives and gets paid.** Owners today are about 2% of jobs, sitting in the state where the industry is. Once sector accounts are national (M04), someone has to decide which states' upper class receives the generic sector's dividends.
- (a) In proportion to local capacity, so income stays where the industry is.
- (b) Into a country pool, split by each state's upper-class population.
- (c) To the capital, or an HQ state.

*Recommend:* (a) for the generic sector, while companies keep their HQ routing. The upper-class population stays at about 2% of jobs.

> **Decided 2026-11-12:** (a). Ideally the upper-class population would vary more than a flat 2% of jobs, but that's fine for now.

**Q12. Slaves.** The spec has slaves filling working-class jobs where slavery is legal, with employers paying their upkeep at minimum-basket cost.
- Do slaves fill jobs before free workers? They're cheaper.
- Who feeds slaves without a job?
- Is legality taken from the existing laws (`law_legacy_slavery`, `law_colonial_slavery`, `usa_slavery_law`, `law_slavery_banned`)?

*Recommend:* yes, slaves fill jobs first; unemployed slaves are fed out of the state's upper-class income; and yes, legality comes from those laws.

> **Decided 2026-11-12:**
> - Slaves fill jobs before free workers.
> - Legality comes from the slavery laws *and* cultural marginalisation: only pops of marginalised cultures can be enslaved.
> - Not as recommended: the upper class doesn't pay for slaves' needs, since that could bankrupt them. Slaves simply receive no income, and their needs should be so small as to be irrelevant.
>
> Follow-ups: Q61, Q62.

**Q13. Bureaucratic jobs.** The spec turns bureaucrats into middle-class government jobs, with administrative capacity = filled / required (§29).
- What sets the number of required jobs?
- Who pays them?
- Do they compete with private jobs?
- What does administrative capacity affect?

*Recommend:*
- Required jobs = population × a law factor.
- The budget's administration line pays them at the state's middle-class wage.
- When there aren't enough middle-class workers, government and private jobs fall short by the same proportion.
- Administrative capacity scales tax efficiency.

> **Decided 2026-11-12:**
> - Required jobs come from bureaucratic strain.
> - The government pays them, and they compete with private jobs.
> - Administrative capacity affects how well the government functions. The politics rework (`toi/documentation/vanadiums_notepad_while_hes_crashing_planes.txt`, "Bureaucratic Capacity") already sketches this: too few bureaucrats cut tax effectiveness and spending effectiveness.
> - Jobs are spread over states by population, and by whether the state is core territory.
>
> Follow-up: Q58.
>
> **Implementation note (M02, 2026-11-12):** bureaucrats compete with private jobs for workers: when a state is short of middle-class pops, government and private jobs fall short in the same proportion. They're left out of the labour utilisation that moves the wage, though, on both the jobs side and the workforce side. Otherwise every rural state, where bureaucrats are the whole middle class and startup fills their jobs exactly, would sit at utilisation 1.0 and see its wage creep up for good. A middle-class shortage still raises the wage through the private jobs it leaves unfilled.

**Q14. Active manpower.** What counts as active manpower, and who is drawn into it?
*Recommend:* HOI4's own fielded and training manpower. It's taken from peasants and the working class in proportion to their numbers, and spread over states by population. Soldiers' pay and consumption stay on the existing military budget and demand lines.

> **Decided 2026-11-12:** fielded and training manpower, since that's what the budget actually pays for. (Total manpower would follow the manpower law more literally.) The rest is as recommended.

---

## Wealth and demand (M03)

**Q15. Unspent pop income (contradiction).** Today pops save toward a target of about a year's income × banking confidence, and spend savings down when the target drops. The spec drops per-pop savings (§15) and has surplus income slowly raising wealth (§31). If pops hold no savings, any income they don't spend leaves the money flow.
- (a) Pops spend all their income every month: more than their wealth basket when income is above its cost, less when below. Wealth, and so the basket's composition, catches up slowly.
- (b) Unspent surplus becomes bank reserves once banking exists, and is tracked as a leak until then.
- (c) Keep pop savings.

*Recommend:* (a). Money flows close by construction, and no stock is needed per pop type.

> **Decided 2026-11-12:** (a), but keep target spending. Pops spend toward a target set by consumer confidence (Q16), not their whole income. There's no savings stock.
> - Income a pop doesn't spend disappears. Strictly it would become bank deposits, but deposits are abstracted (§15).
> - Spending above income becomes debt owed to the banking sector (Q43).
>
> Follow-up: Q59.

**Q16. Consumer confidence.** Today it shifts pops between saving and spending (0.2 to 2). Under Q15 (a) it has no job left.
*Recommend:* remove it from pops. If the modifier stays, it moves to banking confidence (M11).

> **Decided 2026-11-12:** not as recommended. Keep consumer confidence. It sets each pop's target spending, and pops adjust toward that. Don't move its effect to banking confidence.

**Q17. Wealth and saturation.** Is "wealth" today's standard of living (SoL), on the same scale: 1 to 200, with the basket doubling every 10?
*Recommend:* yes. Keep the variable and its scale, and call it wealth in the UI. Saturation means per-good caps on necessities such as food and textiles. Past the cap, extra spending moves to manufactured goods, services and luxuries.

> **Decided 2026-11-12:** yes, but no new saturation mechanic.
> - **Rename SoL to wealth.** The base value was always a wealth level; calling it SoL came from Victoria III. Later, SoL becomes a separate value derived from wealth, so SoL modifiers (pollution, for example) don't change a pop's wealth.
> - **Consumption stays as in the current mod, just optimised.** Each wealth level has its basket of goods (`global.pops_spending_need_at_sol@<good>`), and those tables already set what each level buys.
>
> So M03 is mostly a rename and some refactoring.

---

## National sectors (M04)

**Q18. What counts as a sector.** Proposed: one sector per industry token per country. That's the 25 buildings, the RGOs, railway and port.
*Recommend:* yes.

> **Decided 2026-11-12:** yes.

**Q19. One PM/AM per state-industry, or one per ownership slice (contradiction).** §3.1 gives a state-industry one PM and one AM. §19 says companies run their own PM/AM locally and talks about "PM/AM buckets".
- (a) One PM/AM per state-industry. Companies differ only through modifiers.
- (b) Each ownership slice (the generic sector plus each company present) has its own PM, AM, size and employment.
- (c) Up to two buckets per state-industry whoever owns them, an old method and a new one. This also allows gradual retooling.

*Recommend:* (b). Ownership slices already exist in the data (company holdings), and it's what §19 describes. The cost is about four variables per slice.

> **Decided 2026-11-12:** (a). The spec's "buckets" got garbled when the design conversation was summarised; they're an optimisation. Each industry has one PM/AM pair. Because the accounts are national, a sector can be split by owner (the generic owner plus each company) once, at the national level, with each company's bonuses applied to its own slice. The results are then passed back to the states by each owner's share of the industry there.

**Q20. The target-utilisation controller.** Does the national target replace each industry's `employment_target` (today 10–100%, moving up to +20 or −25 points a month)? The proposed shape is a damped step on the national operating margin: rise while the margin is above a threshold, fall while it's negative, capped at a few points a month.
*Recommend:* replace it, with that shape. The local adjustment stays within a few points of the national target.

> **Decided 2026-11-12:** yes.

**Q21. Where profit goes.** Today a third of profit goes to employees as bonuses. The rest is split between a per-industry cash reserve (capped at about a month of output) and dividends.
*Recommend:* drop the bonuses, since wages are the workers' share, and drop the per-industry cash reserve. Sector profit pays profit tax, then a retained share goes to sector capital (M09), and the rest is dividends to the upper class.

> **Decided 2026-11-12:** yes. The bonuses force financing onto the state side and make industries less profitable than they should be. They existed because the old wage system tended to undershoot, and the floating wage fixed that. Retained capital is national (Q34), which replaces the per-industry cash reserve.

**Q22. Sector debt before banks exist (sequence).** §2.2 gives each national sector debt and interest, but there's no lender until M11.
*Recommend:* sectors can't borrow until M11. Until then, a loss bigger than retained capital is covered by negative dividends from the upper class, and a sector that keeps losing shrinks (Q23).

> **Decided 2026-11-12:** yes.

**Q23. Capacity decay.** Should decay replace today's scrap-based downsizing (switched off)? It would work per state-industry, based on its own trailing margin, which needs one variable per state-industry. Upkeep on idle capacity stays.
*Recommend:* yes, and delete the downsizing code.

> **Decided 2026-11-12:** yes.

---

## Land and subsistence (M05)

**Q24. Where arable land comes from (contradiction with the code).** `state_eco_arable_land_init` sets `arable_land = workforce / 20 + 1` for every state whose history doesn't set it. Only 76 of 1,455 state files do. The spec says land must not come mainly from population (§10).
- (a) Generate it with a script from province terrain and count, written into marked history blocks.
- (b) Write it by hand.
- (c) Keep the population formula as a placeholder until M14.

*Recommend:* (a), with land quality from the same pass and hand overrides on top.

> **Decided 2026-11-12:** not as recommended: keep the population formula as a fallback. It's a stopgap, so arable land doesn't have to be set everywhere at once. The goal is for every state's history to set it. Follow-up: Q63.

**Q25. Reading the subsistence formula.** Taken literally, below carrying capacity K each peasant makes a fixed amount and yield technology only raises K. Above K, each extra peasant makes half. Is that the intent? It means yield technology only matters once a state is crowded. And what does "security" mean as a mechanic: resistance to famine?
*Recommend:* output = (min(P, K) + 0.5 × max(0, P − K)) × a fixed yield per peasant, where technology raises K only.

> **Decided 2026-11-12:** yes, that formula. There's no "security" or harvest-quality mechanic.

**Q26. Crop eligibility.** Proposed: one yes/no per farm sector per state (crop farm, rice paddy, livestock ranch, cotton, luxuries and rubber plantations), set from climate and terrain.
*Recommend:* yes, generated in the same pass as Q24.

> **Decided 2026-11-12:** yes. Q24 dropped the land pass, so where the data comes from is Q63.

**Q27. Rent.** Landowners now take 20% of subsistence output. §28 lists rents among upper-class income.
*Recommend:* keep one rent share on subsistence and commercial farms, paid to the upper class.

> **Decided 2026-11-12:** rent on subsistence only. Commercial farms are ordinary industries with no extra rent, since their profits go to the upper class anyway.

---

## Resources (M06)

**Q28. Where deposit data comes from.** An RGO's size now comes from `base_resource@`, which is read from HOI4's `resources = {}` blocks (commented out by the strip). The spec says vanilla resources are no longer the economic source (§9).
*Recommend:* potential deposits, known deposits and quality become per-good state history variables. HOI4 resources only receive economy output, through `resource_trade`, as now.

> **Decided 2026-11-12:** yes, with a third stage, active deposits:
> - **Potential:** not found yet.
> - **Known:** found and open for expansion, but working it needs investment.
> - **Active:** being worked now.
>
> Follow-up: Q68.

**Q29. Quality, depletion and wood.**
*Recommend:* quality multiplies throughput only, so jobs per size don't change. Deposits don't deplete for now. Forests are a renewable, deposit-like cap.

> **Decided 2026-11-12:** yes.

**Q30. Prospecting.** Today it's random rolls with a chance of a major find, paid for by the government or a company.
*Recommend:* it becomes an investment opportunity (M09), funded from the RGO sector's capital, the general pool or the government. A government "fund prospecting" control comes in M13.

> **Decided 2026-11-12:** yes.

---

## Infrastructure (M07)

**Q31. Who pays railways and ports.** Their transport fee revenue has no payer: the money appears from nowhere.
*Recommend:* each industry pays the fee × its transport demand, as a cost line. That closes the money loop and makes congestion cost producers. It fits §8, because the fee is a rate set by Infrastructure Efficiency, not a market price.

> **Decided 2026-11-12:** no. Charging each industry localises the cost and removes part of the optimisation problem. The fee is small for any one industry, and industries already pay for congestion through lower throughput. The fee money that appears from nowhere only pushes prices up slightly.

---

## Industrial capacity (M08)

**Q32. What "underlying productive industrial capacity" is (§12).** Today arms factories, industrial complexes and dockyards are special industries. Their size follows the HOI4 building, they're always fully staffed, and the state budget pays their wages. History has 303 of them.
- (a) One sector that produces capacity, which the government hires and splits into civil, military and naval use.
- (b) The government contracts a slice of existing manufacturing sectors, which takes that slice out of civilian output.
- (c) A pool derived from total manufacturing capacity.

*Recommend:* (a). It's the cheapest, and it keeps HOI4 production tied to one clear sector.

> **Decided 2026-11-12:** not as recommended: (c) for now. It's simpler, and it matches the TNO-like system the spec grew out of. Long term Strat prefers (b). Follow-up: Q64.

**Q33. How HOI4 buildings follow the allocation.**
- (a) Script sets HOI4 building levels in the states with the most capacity, and HOI4's own factory construction is disabled.
- (b) Buildings stay fixed, and HOI4 modifiers scale how many can be used.

What happens to the 303 factories in history?
*Recommend:* (a), because players see real factory counts, and remove the history factories once M08 derives them. HOI4 building slots limit how many fit in a state. That needs checking.

> **Decided 2026-11-12:** neither: they become offmap factories (`add_offsite_building`, which some decisions already use). All on-map factories are removed. That's also why (b) appeals for Q32 long term: factories become a straight conversion, with no employment to track.

---

## Investment (M09)

**Q34. Reversals from the old spec (contradiction).** Confirm three changes:
1. Each sector keeps its own retained capital, which reverses the old "no per-industry money pools".
2. The investor-type pools are gone with the upper-class merge: landowner or "particular" capital, and capitalist or "general" capital.
3. Geographic capital mobility ("Illinois money stays in Illinois"). The old spec called it a central difference between Qing, Japan and Britain, and the new spec doesn't mention it. Is it dropped, or kept as a second dimension?

*Recommend:* yes to 1 and 2. Drop 3 for now: capital trapped in its sector already makes takeoff hard for backward economies (§13.3).

> **Decided 2026-11-12:** yes to all three.
> 1. Sectors keep retained capital.
> 2. The investor-type pools merge into one general capital pool, part of which comes from each sector's retained earnings.
> 3. Geographic mobility is dropped. States are no longer independent economic units at all.

**Q35. What counts as greenfield (contradiction within the spec).** §13.3's "new sectors" with no retained capital are new to the *country*. §13.5's throttle, "one new establishment per sector per month", is about new *states*.
*Recommend:* a national sector that opens its first plant in a new state pays for it from its own retained capital, subject to the §13.5 throttle. Only a sector new to the country needs outside capital: the general pool, credit, the government or foreigners.

> **Decided 2026-11-12:** as recommended, but established sectors can always draw on those outside sources as well.

**Q36. Does the upper class invest?** Today capitalists and landowners divert part of their income to the investment fund. While investment is off, that money disappears.
*Recommend:* no. Dividends are spending money only. The general pool is fed by transfers from sectors, credit, the government and foreign money.

> **Decided 2026-11-12:** not as recommended. People invest their own money all the time, so pops can invest. Their money goes into the general pool, which keeps it cheap to compute. Unlike business reinvestment, it comes out of income that has already paid income tax. Follow-up: Q60.

**Q37. Who owns what the government pays to build?** Does capacity the government funds become state-owned (a state slice), or a grant to the generic sector?
*Recommend:* a grant by default. State equity becomes an option once companies exist (M10).

> **Decided 2026-11-12:** grants by default, though it may depend on the case.

**Q38. PM and AM upgrades.**
*Recommend:* an upgrade is an opportunity type, funded from the sector's retained capital through the same tiers. Settle the AM labour-cut clamp first, or the AI will make losing upgrades. Archive segment 02 recommends cuts as a percentage of the PM's share.

> **Decided 2026-11-12:** yes. AM labour cuts are additive percentages, not multiplicative, which makes the maths easier, and jobs never go below zero.

**Q39. Incentives.** `incentives_modifier` now scales pop investment appetite, which goes away under Q36, and it also feeds a tax factor.
*Recommend:* incentives shift the ROI tier thresholds, acting as a property-rights risk premium. Or remove it.

> **Decided 2026-11-12:** not as recommended. Incentives scale pop investment and industry reinvestment, meaning the share of profit kept as retained earnings instead of paid out as dividends. It's a big lever: an economy with bad incentives shouldn't really grow.

---

## Companies (M10)

**Q40. Build on the MVP?** The MVP stores company records globally, keyed by id, with holdings per state and building, and dividends pulled by the HQ state.
- Should the generic sector be one more ownership entity, run through the same code path?
- When a company fails, does its capacity go back to generic ownership, with its loans written off against bank capital?

*Recommend:* yes to all three.

> **Decided 2026-11-12:** yes, build on the MVP. It wasn't finished, and the original full company plans aren't available.
> - Each country has its own generic sector. Companies are more permanent entities.
> - A failed company's capacity goes back to generic ownership, and its loans are written off.
>
> Strat's notepad has a plan for company failure. Follow-up: Q66.

**Q41. Founding companies.**
- (a) Keep dynamic founding, now funded from the general pool.
- (b) Only companies defined at game start.
- (c) Both.

*Recommend:* (c), with the startup-defined companies built first.

> **Decided 2026-11-12:** (c), as was planned.

---

## Banking (M11)

**Q42. One bank per country.** One aggregate bank per country, as the disabled one is, with the specialist banks of §21.8 acting as lending priorities on it?
*Recommend:* yes.

> **Decided 2026-11-12:** yes. Specialist banks weren't on Strat's original idea sheet (an AI added them while the spec was drafted), but they're not a bad idea.

**Q43. Who borrows.** Sectors and companies borrow from the bank. Does government debt (domestic and foreign, interest around 8%) also become a bank loan, competing with private credit, or does it stay separate?
*Recommend:* it stays separate in this pass.

> **Decided 2026-11-12:** pops borrow from the bank too. The bank doesn't record which pops borrowed: pop debt belongs to the bank of whichever country owns the state. Government bonds stay separate for now, though ideally they'll draw on the same credit market eventually. Follow-up: Q59.

**Q44. Where bank reserves come from.** There are no explicit deposits (§15), and the spec leaves the link between base money and reserves open.
*Recommend:* reserves are a share of base money held by banks, set by financial development, rather than a separate stock.

> **Decided 2026-11-12:** reserves come from the country's base money, created by minting, × its banking confidence. At 100 banking confidence, all base money is held in banks as reserves. Reserves move slowly toward that target rather than jumping, but bank runs can still drain them. Follow-up: Q65.

---

## Money and currency (M12)

**Q45. Currency area.** Does each country have its own currency, or does each market (a customs union of subjects and members) share one?
*Recommend:* one per market. Prices are already per market.

> **Decided 2026-11-12:** one per market.

**Q46. What the price level scales (contradiction risk).** §18.1 says domestic inflation is only a nominal scaling. That only works if trade compares *deflated* prices. Otherwise a country that inflates 2× sees every import as cheap.
*Recommend:*
- The price level P scales base prices, and so target prices, construction costs and upkeep.
- Wages pick up P through the inflation term already designed into `base_wage_update`.
- Trade divides domestic prices by P and applies the exchange scalar before comparing them with world prices.
- Real GDP = nominal GDP / P.
- Every country starts with money supply equal to money demand, so P = 1.

> **Decided 2026-11-12:** not as recommended. Inflating every value risks overflow in HOI4.
> - **Every value stored and computed in-game stays real:** 1857 British pounds, at the current scale (1,000 = £1M).
> - **The price level concerns only money in circulation:** P × Y = M × V. Velocity V is probably a constant, possibly partly driven by consumer confidence.
> - **Trade compares real prices,** adjusted by relative exchange rates, and nothing else.
> - **Nominal values may come later, as UI only.** Each currency would get a value against the pound, and scripted localisation would show nominal amounts.
>
> Follow-up: Q67.

**Q47. Commodity reserves.** Is the one "valuables" good the reserve commodity, covering gold and silver together?
*Recommend:* yes. The government buys valuables on the market into its reserves, and their fixed price of 2× base goes away.

> **Decided 2026-11-12:** yes. Valuables stand for gold, silver, gems and other valuables.

**Q48. Trade balance.** Nothing records import or export value today. There's only trade profit: the gap between local and world price, minus tariffs and shipping.
*Recommend:* record export value − import value per market, settled against reserves.

> **Decided 2026-11-12:** the context above was wrong: trade value is already recorded per good (`trade_value@<good>` is the traded amount × price, less tariffs, and `trade_value` holds the total). Add import value and export value per market, and the total trade balance.

**Q49. Seigniorage.** Does newly created base money go to the treasury?
*Recommend:* yes. That's how printing money pays for deficits and causes inflation.

> **Decided 2026-11-12:** yes. The treasury receives the minted quantity ÷ P, which converts it to real money.

---

## Government and laws (M13)

**Q50. Economic-system laws.** There's no laissez-faire / interventionist / planned category yet. The existing economic laws are trade, mobilisation, tax rates, child labour, work hours and land property, plus the central-bank laws in internal politics.
*Recommend:* a new law category.

> **Decided 2026-11-12:** not as recommended. The politics rework already has a full law set in progress, in `toi/common/ideas/_internal_politics_tokens.txt`, and the economy uses it instead of the old laws. The relevant categories include `economic_system`, `monetary_system` and `financial_system`. Follow-up: Q61.

**Q51. Which controls come before balance.**
*Recommend:* only what each system needs in order to be tested, with the AI on defaults and the existing `ai_budget`:
- existing: budget sliders and tariffs;
- new: sector subsidies and taxes, government investment, target utilisation (planned economies), the policy rate, the reserve requirement and minting.

The rest of §21 is content for later.

> **Decided 2026-11-12:** yes.

---

## Cross-cutting

**Q52. Close every money flow.** Every money flow would have a payer and a receiver: no money from nowhere, no leaks. A simulator probe would check the residual each month. Today's known breaks are transport fees (Q31), pop investment (Q36), pop savings (Q15) and bankruptcy wipes.
*Recommend:* yes. The money supply and inflation in M12 mean nothing without it.

> **Decided 2026-11-12:** no. Money is created and destroyed all the time, and the money in circulation doesn't need tracking. Base money is a value that rises with minting. Inflation affects:
> - stored money (inflation lowers its real value, deflation raises it);
> - loans;
> - wages (inflation cuts real wages);
> - perhaps things outside the economy, such as stability.
>
> Follow-up: Q67.

**Q53. Name clash.** In code, `industrial_capacity` and `industrial_capacity_use` are Infrastructure Efficiency's supply and demand, and their modifier names appear in 119 files. §12 uses "industrial capacity" for productive capacity.
*Recommend:* keep the code names, and give the §12 concept another name in code, such as `factory_capacity`.

> **Decided 2026-11-12:** keep the code names. The §12 concept is called the **Manufacturing Base** (`manufacturing_base` in code).

**Q54. Systems the spec doesn't mention.** These would stay as they are unless a milestone has to touch them: trade routes and the trade AI, tariffs, the budget lines, construction (goods bills delivered over time), projects, technology unlocks, population growth, economy of scale, the economic cycle, and the debt and bankruptcy events.
*Recommend:* yes.

> **Decided 2026-11-12:** yes.
>
> **Amended 2026-11-12 (M00):** the economic cycle is switched off during the rework (`global.eco_cycle_enabled = 0`) and back on in M14, the same as debt. Once the month counter worked, its threshold flips added noise to every simulator comparison.

---

## Follow-up questions (raised 2026-11-12)

These come out of the answers above. Strat answered them on 2026-11-12.

**Q55. Where the PM/AM cache lives (M04).** Strat asked to confirm that a cache exists. It does: §6 has the country cache each PM/AM combination's output value, input cost, labour and productivity, and M04 builds it. But prices are per market (the leader holds them and the members copy them), and after Q7 they change only once a month. So the raw economics are the same for every country in a market. Proposed layers:
- **Global:** static PM and AM data. This exists already (`global.pm_output_amount@` and so on).
- **Market:** output value and input cost per unit of size, and labour per class, at the market's prices. The market leader computes these once a month, after prices move, for the combinations in use.
- **Country:** technology and law modifiers (throughput, employment, input factor), as a few scalars per sector.
- **Owner slice** (Q19): company bonuses.
- **State:** local wage, Infrastructure Efficiency, state modifiers, deposit or land quality, and economy of scale.

*Recommend:* this layering, so the cache lives at the market, not the country. Output value and input cost stay separate, because some modifiers scale only inputs. The getters read the cache and stay trigger-safe.

> **Decided 2026-11-12:** yes, with one addition: each country in a market can have its own modifiers, beyond technology and laws, including per-PM ones such as `pm_<x>_throughput_modifier`. The country layer applies all of them to the market's values, per PM/AM combination where a modifier is per PM, before any state reads them.

**Q56. What the weekly trade tick reads (M01, from Q7).** If the actual price moves only monthly, the weekly trade AI sees the same price gap four weeks in a row and keeps adding volume, so trade overshoots within the month.
- (a) The weekly tick still recomputes supply, demand and the target price, and the trade AI reads the target. The target closes as trade adds supply. The actual price, which revenue, wages and pop spending use, steps once a month.
- (b) The trade AI reads the actual price, and each route's volume can change only so much per week.

*Recommend:* (a). The weekly tick keeps its supply and demand recompute, and the price step moves to the monthly tick.

> **Decided 2026-11-12:** (a).
>
> **Implementation note (M01, 2026-11-12):** the trade AI doesn't add volume step by step. `evaluate_best_trade_quantity` solves directly for the volume that brings the market's target price to the world price plus costs, so a stale price couldn't have made it pile on. The weekly overshoot that did exist came from the two "minimum trade" rules. They checked `supply@` / `demand@`, which include last week's trade, so a route the evaluation had just cut to 0 was restored only every other week. About 30 small countries toggled 1-unit coal imports on and off, and ENG's exports were rationed between 34 and 2 in alternate weeks. M01 makes those rules check `production@` / `need@` instead. Weekly trade now settles in one week.

**Q57. How qualifications work (M02, from Q10).** There are two designs:
- **The code** has a cap model inside `pops_convert`. Literacy caps workers, professionals, specialists and bureaucrats. Schooling caps professionals and specialists. Education caps specialists, but that check compares a variable with itself, so it never applies. All the caps sit at 100% today, so nothing binds.
- **Strat's notepad** (`toi/documentation/Strats_notepad_while_hes_at_uni.txt`, "Qualifications") has a stock model:
  - Pops gain skilled and educated qualifications each month from literacy, schooling, education, wealth and the workforce mix.
  - They lose them through death, conversion and decay.
  - Gains are cut for oppressed and non-accepted cultures, and under serfdom.
  - Each pop type needs a set number of qualifications per thousand.

The options:
- (a) Build the stock model in M02, as two stocks per state, skilled and educated. The middle class needs skilled qualifications, and the upper class needs skilled and educated. The culture and serfdom cuts come from laws (Q61) and marginalised cultures.
- (b) Map the cap model onto the classes (literacy caps the middle class, schooling the upper class), and build the stock model later.

*Recommend:* (a). With every cap at 100%, nothing holds back industrialisation today, and the stock model is the plan that was being worked on. The amounts are §34 tuning.

> **Decided 2026-11-12:** (a), the notepad's stock model; the cap model was a stopgap. Not as recommended: use a **single qualifications value** instead of skilled and educated. The upper class needing "educated" isn't the intent. Both the middle and upper classes need qualifications, in amounts settled during tuning.

**Q58. What makes bureaucratic strain (M02, from Q13).** Nothing in the code computes strain yet. Proposed: strain = the sum over states of population × a core weight, × a factor from the bureaucracy law (`bureaucracy_tokens`). In M13, government programmes such as education, welfare and policing add to it. A state's required bureaucratic jobs are its share of the strain.
- Does a non-core state need more bureaucrats per head than a core state, or fewer?
- Are all bureaucrats middle class? The notepad puts upper-level bureaucrats in the upper class.

*Recommend:* non-core states count at half weight, since they're governed lightly, which matches their lower tax yield. All bureaucratic jobs are middle class for now.

> **Decided 2026-11-12:**
> - Non-core states need **fewer** bureaucrats per head than core states.
> - Ordinary bureaucrats are middle class.
> - In addition, the capital has some upper-class government jobs, for department heads and senior bureaucrats who actually make decisions.

**Q59. Pop debt before banks exist, and where it's stored (M03 and M11, from Q15 and Q43).** Target spending = earnings × consumer confidence (0.2–2), so a confident pop can spend up to twice its income, and the excess becomes debt. The bank only arrives in M11. The code already has stubs for this: `p_bank_lent_to_pops_k`, creditworthiness, debt interest and repayment, and confidence penalties for heavy debt service.
- **Before M11:**
  - (a) M03 builds the debt stock and its repayment, with no interest. The bank becomes the creditor in M11.
  - (b) Spending is capped at income until M11.
- **Storage:** one debt stock per state and class, with the bank holding the country total. When a state changes owner, its pops' debt moves to the new owner's bank.

*Recommend:* (a). Store debt per state and class, for the working, middle and upper classes only, since peasants and slaves don't borrow.

> **Decided 2026-11-12:** as recommended: (a), stored per state and class for the working, middle and upper classes.

**Q60. Who invests, and out of what (M03 and M09, from Q36 and Q39).** Proposed: the middle and upper classes put a share of their after-tax income into the general pool, before target spending is worked out. Incentives scale the share. The working class, peasants and slaves don't invest. Until M09 builds the pool, the money vanishes, as it does now.
*Recommend:* this.

> **Decided 2026-11-12:** as recommended.

**Q61. Reading laws before the politics rework lands (M02 onward, from Q12 and Q50).** The new laws are skeletons: empty modifiers, `allowed = { always = no }`, and an `on_add` that sets `current_law@token:<category>`. No country history sets them yet. The old laws (`0_eoanb_demographic_laws.txt`, `0_eoanb_economic_laws.txt`) are the ones in play. M02 already needs slavery legality, and the qualification cuts need citizenship and social mobility (`law_serfdom`).
- When will country history start setting the new laws?

*Recommend:* economy code reads laws only through small scripted triggers, such as `eco_slavery_legal`. Each one checks `current_law@token:...` and falls back to the old ideas until the new laws are set, so the switch happens in one place.

> **Decided 2026-11-12:** read from the new laws only, with no fallback to the old ideas. Laws act on the economy through modifiers in `modifier_definitions`, which support yes/no values (`value_type = yes_no`, as `state_land_allowed` does). The default is that slavery is allowed: the modifier marks the ban, so it comes from banning slavery, not from allowing it. Until country history sets the new laws, every country counts as allowing slavery, and only marginalised cultures can be enslaved anyway.

**Q62. Slaves in the labour market (M02, from Q12).** Slaves get no income, so a slave job costs its employer nothing. Do slaves count as labour supply for the state's floating wage? If they do, plentiful slaves hold down free working-class wages, which is historically right, and farms in slave states are very profitable.
*Recommend:* slave jobs cost nothing, and slaves count in the labour supply that sets the wage.

> **Decided 2026-11-12:** yes.

**Q63. Crop eligibility and land quality without a land pass (M05, from Q24 and Q26).** Q24 keeps the population fallback for arable land, so there's no land-generation pass for crop eligibility to share.
- (a) A script writes crop eligibility into marked history blocks for every state, from province terrain (`map/definition.csv`) and latitude. Land quality defaults to 1 unless history sets it.
- (b) Every crop is eligible everywhere unless history says otherwise.

*Recommend:* (a). With (b), cotton grows in Scotland until someone writes the data.

> **Decided 2026-11-12:** neither. Uncommon crops default to not eligible, and history makes them eligible where they grow. Common crops default to eligible. There's no generator script. Which crops count as uncommon is Q71.

**Q64. What the Manufacturing Base comes from, and what it costs (M08, from Q32 and Q33).**
- Is it derived from manufacturing capacity, or from real output (capacity × utilisation, valued at base prices)?
- Does the government pay for its factories? Does a military allocation take output away from civilian goods?

*Recommend:*
- Real output of the manufacturing sectors at base prices, ÷ a constant per factory, so idle plants and price swings don't create factories.
- Under (c), no payment and no cut to civilian output. Military production already pays through the goods `calculate_military_demand` buys. Option (b) adds both later.
- Offmap counts are set with `add_offsite_building`, split by a national civilian / military / naval allocation.

> **Decided 2026-11-12:** real output, as recommended. There's no cut to civilian output for now; that may come later. Not as recommended: the state does pay to sustain the "contract", as a monetary cost per factory in the budget.

**Q65. Base money comes before banking (sequence, M11 and M12, from Q44, Q45 and Q49).** Reserves need base money, which was planned for M12. Separately, Q45 gives each market one currency, but Q44 talks about a country's base money.

*Recommend:*
- Move base money and minting into M11. M12 keeps the price level, money demand, inflation's effects, valuables reserves, the trade balance and exchange rates. P is 1 until M12, so seigniorage equals the minted amount until then.
- Base money is held per market, and only the market leader mints. Each member country's bank takes reserves from its GDP share of the market's base money × its own banking confidence.

> **Decided 2026-11-12:** yes, plus a transition for a country that leaves a market. It takes a share of the market's base money equal to its share of the market's GDP. Money and money demand then move in proportion, so neither side's price level or inflation rate jumps. Follow-up: Q69.

**Q66. How companies fail (M10, from Q40).** Strat's notepad ("Failing Companies") has two routes, a player bailout, and laws deciding what's allowed:
- **Chapter 11 reorganisation:** 6–24 months with dividends suspended, throughput bonuses halved, no expansion, a valuation hit, and shares passed to creditors.
- **Chapter 7 liquidation:** assets are sold, and shareholders get nothing.

The politics rework has insolvency laws (`insolvency_law_tokens`: peonage, debtors' prison, creditor liquidation, bankruptcy discharge, bankruptcy, debt restructuring). The MVP has no shares or valuations.
*Recommend:* M10 builds liquidation and the player bailout. Liquidation sends capacity to the generic owner, and writes loans off against bank capital once M11 exists. Reorganisation goes to the backlog until shares exist, gated by the insolvency laws.

> **Decided 2026-11-12:** yes.

**Q67. What inflation erodes (M12, from Q46 and Q52).** Proposed:
- Each month, nominal stocks are rescaled by P_old ÷ P_new: the treasury, domestic government debt, bank loans, pop debt, and the floating base wage, which then recovers through utilisation.
- Bank reserves follow base money ÷ P.
- High inflation costs stability.
- Foreign debt is owed in another currency, so domestic inflation doesn't shrink it. It moves with the exchange-rate scalar instead.

*Recommend:* this list.

> **Decided 2026-11-12:** yes, except for foreign debt: it shrinks with *foreign* inflation, the inflation of the currency it's owed in, and also moves with the exchange rate. Follow-up: Q70.

**Q68. Active deposits and RGO size (M06, from Q28).** Is `active_deposits` the same thing as an RGO's size, one unit each, or a separate stock?
*Recommend:* the same value, stored once as the size. Known deposits minus size is what investment can still open up.

> **Decided 2026-11-12:** yes.

> **Note, 2026-11-14 (M06):** Strat meant known deposits as the found deposits nobody works yet. M06 stores them including the worked part, so they cap the size the way arable land caps farms. Strat kept it that way, as more consistent. The unworked part is `known_deposits@` − `size@`, and every operation works out the same either way.

---

## Second follow-ups (raised 2026-11-12)

These come out of the answers to Q55–Q68. Strat answered them on 2026-11-12.

**Q69. Joining a market (M11 and M12, from Q65).** Leaving is settled: the country takes the market's base money × its share of the market's GDP. Joining is the mirror image:
- The joiner's base money converts into the market's currency at the ratio of price levels (M × P_market ÷ P_joiner), so the money keeps its real value. If both sides had settled price levels, the merged price level doesn't jump.
- Commodity reserves (valuables) back the currency, so they move the same way: a leaver takes its GDP share, and a joiner adds its own.
- Bank money needs nothing, since each country keeps its own bank.

*Recommend:* this.

> **Decided 2026-11-12:** yes to all three. Each country's share of its market's base money is needed every month anyway, because the part of base money inside a country is what counts toward its bank reserves (Q44). Leaving and joining just reuse that share.

**Q70. Which foreign inflation shrinks foreign debt (M12, from Q67).** Foreign debt in `national_debt_update` has no creditor, so there's no particular foreign currency for it to follow.
- (a) A world price level: the GDP-weighted average of every market's P. The exchange rate is taken against it too.
- (b) The currency of the largest market (Britain's in 1857).
- (c) Record the creditor market for each debt.

*Recommend:* (a). It's one global value, with no new data per debt.

> **Decided 2026-11-12:** (c). A foreign loan comes from a specific creditor: Mexico starts with loans from the UK, Spain and France, for example. Each debt follows the inflation of its creditor's currency, and the exchange rate between the two currencies. The context above was wrong, and the data already works this way: `national_debt_update` stores debt per creditor as `debt_to_bank_k@<tag>`, over the `debt_to_bank_country` array, and Mexico's decisions read `debt_to_bank_k@ENG`, `@FRA` and `@SPR`. Follow-up: Q72.

**Q71. Which crops are uncommon (M05, from Q63).** Six farm sectors use land. Proposed:
- **Common, eligible unless history says no:** crop farm and livestock ranch.
- **Uncommon, eligible only where history says yes:** rice paddy, cotton plantation, luxuries plantation and rubber plantation.

*Recommend:* this. Rice counts as uncommon because outside monsoon Asia it grows in only a few places.

> **Decided 2026-11-12:** as recommended. Crop farm and livestock ranch are common, and everything else isn't.

---

## Final question (raised 2026-11-12)

**Q72. Who receives interest on foreign debt (M11 and M12, from Q70).** The debt is stored per creditor, but `national_debt_update` adds all foreign debt together, charges one `foreign_interest_rate` on it, and pays the interest to no one. The disabled bank was built to hold loans to other countries (`bank_lent_to_countries_k`). Q43 keeps domestic government bonds outside the bank for now.
- (a) The interest disappears, as now (Q52), and a default hurts no one but the borrower.
- (b) The creditor country's bank holds the debt as a loan. The interest is bank income, charged at that bank's lending rate plus a premium for the borrower's credit rating. A default hits that bank's capital, so a Mexican default squeezes credit in Britain.
- (c) The interest goes to the creditor's general investment pool, as bondholders' income.

*Recommend:* (b), from M11 onward. Until then the interest disappears. It ties financial crises across borders, as the spec wants instability to come from finance (§14), and the old bank already has the structure. Q43's domestic bonds stay outside the bank.

> **Decided 2026-11-12:** (b).

---

## Pops and labour follow-ups (raised 2026-11-12, M02)

These came up while reading the code for M02. Two findings first, because they change what the M02 baseline means:
- **Capitalists never exist.** `employment_update` adds each industry's owner jobs from a temp, `i_owner_jobs`, that nothing sets, so no industry has owner jobs. The capitalists start with no workforce, `pops_update` skips them, and their dividends reach no one. In Strat's July 1857 save, ENG's capitalists are booked 2,132 a month in dividends, with no workforce and no earnings. ENG's 94K landowners have no jobs either, so all of them count as unemployed. M02 rewrites this code, so the upper class gets its owner jobs and that income. GDP, prices and sales tax will move against the baseline for this reason alone.
- **The demographics code's state culture tallies don't work.** `is_owner_primary_culture` and the other `is_owner_*_culture` triggers check `culture_temp`, but the loop in `sort_state_culture` sets `cc`. `is_owner_marginalized_culture` reads `OWNER.pops_primary_marginalized_array`, which doesn't exist. The tallies are also refreshed only when an effect changes a state's cultures, never at startup. M02 computes its own culture shares from `pops_culture_array`, so it doesn't depend on them. Strat: leave the demographics code alone.

**Q73. Where slaves come from (contradiction).** No state history sets slaves, so every state starts with none, and nothing creates them. Q12 and Q61 say only pops of marginalised cultures can be enslaved, and that every country counts as allowing slavery until history sets the new laws. ENG's 1857 history marginalises the Irish (USA and CSA marginalise African Americans; BRA and ARG Afro-Brazilians, pardos and Amazonians; TAI the Manchu). So a rule that enslaves marginalised pops by itself would enslave Ireland.
- (a) History sets a starting slave share for each state, as a share of its workforce. Afterwards slaves change only through population growth and emancipation, and nobody is newly enslaved. Each month the slaves are capped at the state's marginalised-culture share, or at 0 where slavery is banned. Freed slaves become working class.
- (b) At startup, every marginalised-culture pop becomes a slave wherever slavery isn't banned. That needs Britain and others to ban slavery in their history first, which needs the new laws.
- (c) Free marginalised pops become slaves each month at some rate, where slavery isn't banned. Same problem as (b).

*Recommend:* (a). In 1857 the big slave populations (the US South, Brazil, Cuba) grew by birth, and the Atlantic trade was nearly closed. To test it while the map is stripped: put the 1860 census shares into a few US southern states (Virginia about 31%, South Carolina 57%, Mississippi 55%), in a marked `# >>> rework test slaves` block. The test bed is British, and Britain has no slaves.

> **Decided 2026-11-12:** (a), with the test shares in a few US southern states. Strat notes that Britain would start with slavery abolished anyway.

**Q74. Do qualifications leave with pops that move down?** The notepad loses qualifications through death, conversion and decay. Its stocks belonged to each pop type, so a pop that changed type took its qualifications with it. Q57 makes it one stock per state, which the middle and upper classes draw on, so there's no type for them to belong to. If a move down still destroys them, every month in which middle-class pops fill working-class jobs destroys qualifications, and industries' hiring swings (+20 / −25 points a month) would wear the stock down.
- (a) As the notepad: a pop that moves down loses its share of qualifications.
- (b) They stay in the state's stock, so the same people can move back up when jobs return. Deaths and decay take a share of the stock each month.

*Recommend:* (b).

> **Decided 2026-11-12:** (b).

**Q75. Qualification inputs are flat today.** The notepad's gains come mostly from literacy, schooling and education. These are state percentages that default to 100 everywhere (`global.pops_literacy_percentage` and the rest), and no history sets them. With the cap model gone, qualifications are the only thing that reads them. At 100, every state gains at the top rate per head, and only wealth, the class mix and the culture cuts make a difference.
- (a) Lower the defaults to rough 1857 world levels (literacy 20%, schooling 10%, education 0.5%), give ENG its own values in country history since it's the test bed (about 60%, 40% and 2%), and set everyone else in M14.
- (b) Keep 100 until M14.

*Recommend:* (a). Otherwise qualifications can't hold anyone back, which is their point (Q10).

> **Decided 2026-11-12:** (a).

**Q76. Culture cuts before the laws exist.** The notepad cuts gains by law: under slavery laws −100% for oppressed cultures and −50% for non-accepted ones, down to −40% and 0 under full equality. In the code's four culture tiers, oppressed is marginalised and non-accepted is normal: anything not primary or promoted. No country has the new laws yet (Q61).
- (a) A base cut from culture status alone, since marginalisation is already history data. Modifiers that the citizenship and slavery laws set later change it.
- (b) No cut until the laws set modifiers.

*Recommend:* (a), starting from the notepad's middle row, limited equality: −50% for marginalised cultures and −10% for non-accepted ones. The serfdom cut for peasants is a law, so it's a modifier with no effect until history sets the law.

> **Decided 2026-11-12:** (a).

**Q77. What the bureaucrats' pay replaces.** `administration_spending` is now 0.5% of pop earnings, plus `administration_cost_per_c` × population and `administration_cost_per_gdp` × GDP, all × (1 + `administration_cost_factor`) and ÷ bureaucratic efficiency. It pays no one. ENG's is about 220 a month, of which the earnings term is about 50 before the factors. The bureaucrats' pay is filled jobs × their class's wage multiple × the state's base wage, and it goes to them as wages. At about 1.5 jobs per 1,000 people (Britain had roughly 40,000 civil servants for 28 million), ENG's payroll would be about 350 a month.
- (a) The payroll replaces the earnings term. The per-capita and per-GDP terms, the cost factor and efficiency stay, applied only to those terms, so content that uses them keeps working and the payroll paid equals the wages received.
- (b) The payroll is added to today's line.
- (c) The payroll replaces the whole line, and the modifiers are reworked to act on required jobs.

*Recommend:* (a). M13 can do (c) when it reworks the budget.

> **Decided 2026-11-12:** (a).

**Q78. Does administrative capacity cut taxes in M02?** Capacity = filled ÷ required bureaucratic jobs. The politics notepad has a shortage cut tax effectiveness and spending effectiveness. Nothing in the code models spending effectiveness yet.
- (a) M02 applies capacity to income, sales and corporate tax collected, so a short bureaucracy loses revenue. How strongly is tuning. Spending effectiveness waits for M13.
- (b) M02 only stores capacity, and M13 applies it.

*Recommend:* (a). Otherwise the bureaucracy costs money and labour from the day it exists but changes nothing.

> **Decided 2026-11-12:** (a).

**Q79. Merging the owners' investment modifiers.** The upper class replaces capitalists and landowners, but `capitalists_investment_contribution_factor` and `landowners_investment_contribution_factor` are used in about 30 places of content: ideas, leader traits, decisions, balance of power and static modifiers. M03 decides who invests (Q60: the middle and upper classes).
- (a) Merge them now into `upper_class_investment_contribution_factor`, adding the two values where a block has both. M03 adds the middle class's.
- (b) Keep both until M03, with the upper class using the capitalists' one.

*Recommend:* (a). The diverted money disappears until M09 anyway, so for now the only effect is on how much the upper class spends.

> **Decided 2026-11-12:** (a).

**Q80. Bureaucrats against the speed target (contradiction).** M02's "done when" asks for the pop pipeline to cost about half what it does now. In the baseline (`runs/m02_base`, 60 months) it costs 12.6 s of the 42 s country tick: `pops_update` 4.6 s, `employment_update` 3.4 s, `update_country_pop_stats` 2.0 s, `on_monthly_pops` 1.6 s and `pops_balance` 0.8 s. `pops_update` already skips pop types with no workforce, and the stripped map's states mostly have two (peasants and landowners). Going from ten types to five halves the loops over every type, but Q58 puts bureaucrats in every state, so almost every state gains a middle class: a third active class, and about 1.4 s more of `pops_update`.
- (a) Keep Q58's spread. M02's target becomes "no slower than now", and the rest of the speed-up comes in M03, which refactors `get_pop_needs` (1.8 s) and removes the savings steps.
- (b) Put bureaucratic jobs only in states above a population threshold, or only in each country's largest states, so most rural states have no middle class.

*Recommend:* (a). (b) would put whole provinces outside the administration, which Q58 didn't intend.

> **Decided 2026-11-12:** (a).
>
> **Measured (M02, 2026-11-12):** run against the old code under the same conditions (`runs/m02_base_rerun`), the pop pipeline costs 13.3 s against 14.0 s, 5% less. `pops_update` grew 27% for the extra class, and every loop over the pop types halved. Details in M02's Results.

## Wealth and demand follow-ups (raised 2026-11-12, M03)

These came up while reading the code for M03, together with a bug Strat reported: sparse states with plenty of land start almost entirely upper class (Q84). The baseline is `runs/m03_base` (`world_1857_eng`, 60 months, `--watch-file watches/m03.txt`).

**Q81. The startup overspend becomes debt (contradiction).** Startup sets each class's wealth against base prices, before the markets open and before the first tick sets bonuses, dividends and taxes. So at month 0 London's pops spend about three times what they earn (working class 866 against 299, upper class 1,163 against 206), and they keep overspending until wealth catches up in month 3. Today that gap is money from nowhere. Under Q15 and Q59 it all becomes debt: about 930 for London's working class (1.5 months' income) and 1,470 for its upper class. At today's repayment rate, 4% of the debt a year, it takes decades to clear, and it lowers confidence by under 1% through the debt-service penalty.
- (a) Accept it until M14, which balances the start.
- (b) No borrowing in the first tick, whose figures come from startup. That removes about 60% of it.
- (c) Set starting wealth at actual prices at the end of startup (`_state_fin`). Month-0 earnings are understated, though, so classes would start too poor and climb back over a few months, and month-1 wealth would no longer match M02.

*Recommend:* (a). Until M14, debt is only being tested as a mechanism.

> **Decided 2026-11-12:** (a). Accept it until M14.

**Q82. Classes that can't borrow.** Target spending is earnings × consumer confidence, and ENG's confidence is 108.7: 100 at peace, plus the stability bonus. So every class aims to spend about 9% more than it earns, every month. The working, middle and upper classes borrow the difference (Q59). Peasants can't borrow.
- (a) Cap peasants' target at their income. Confidence above 100 can't make them overspend, and below 100 it still cuts their spending.
- (b) Leave it. Peasants overspend and owe nothing, which is money from nowhere.

*Recommend:* (a), so spending above income always becomes debt. Peasants sit at the wealth floor until M05 anyway.

> **Decided 2026-11-12:** (a). Peasants' target is capped at their income.

**Q83. Earnings become gross income.** Q36 and Q60 take investment out of income that has already paid income tax. The budget works out income tax from `pops_earnings`, so `pops_earnings` has to be gross income. Today it's net of investment: the upper class's investment is taken off before tax. Gross earnings raise ENG's `pops_earnings_avg` by about 13% (its upper class invests about 1,460 a month). That average also sets military payroll, the research cost, the tax brackets and the trade AI's productivity bounds.
- (a) `pops_earnings` is gross income, and investment is one of its uses, like spending. Accept the knock-ons.
- (b) Keep `pops_earnings` net of investment, and add a second variable for the tax base.

*Recommend:* (a). Everything that reads earnings means gross income.

> **Decided 2026-11-12:** (a). Gross income, and accept the knock-ons.

**Q84. Subsistence owner jobs (Strat's bug report).** Owner jobs on subsistence land are 2% of the land's capacity, not of the peasants who farm it, and startup fills the upper class before it counts the peasants. So a sparse state with plenty of land becomes all upper class. In the simulator, South Dakota's upper class is 4.46K of its 4.49K workforce. 121 states start above 10% upper class, and 42 above 50%. Nothing else causes it: excluding these jobs, only Washington DC (senior government jobs, 9%) is above 5%. The fix: owner jobs follow the peasants, and startup takes the landowners out of the peasants after the other classes have their jobs. Which peasants count?
- (a) Those on the arable land, up to its capacity. States with more peasants than land don't change: London keeps 13.8K.
- (b) All peasants, including those on marginal land. Crowded states gain landowners: London goes from 13.8K to 24.5K, and India and China gain the most.

*Recommend:* (a). It changes only the states that were wrong.

> **Decided 2026-11-12:** not as recommended. (b): owner jobs are 2% of all peasants, including those on marginal land.

Saves made before the fix keep their all-upper-class states, because `pops_balance` only moves a surplus into another class's shortfall. Start a new game.

---

## National sectors follow-ups (raised 2026-11-13, M04)

These came out of reading the industry code for M04. Strat answered Q85–Q91 on 2026-11-13.

**Q85. Which industries become sectors.** Q18 makes every industry token a sector. Subsistence farms are worked by peasants on land, and M05 reworks them. Arms factories, industrial complexes and dockyards are always fully staffed and paid by the state, and M08 reworks them.
*Recommend:* leave these four out of the sector layer until their own milestones, so neither is written twice. Sectors cover the 25 buildings, the RGOs, railway and port.

> **Decided 2026-11-13:** yes.

**Q86. Profit tax (step 6).** Corporate tax is now the rate × the upper class's dividends, subsistence rent included, and the upper class pays it (M03). Step 6 has sectors pay profit tax before the retained share.
*Recommend:* each sector pays corporate tax on its positive operating profit only, with no tax on losses and no carry-forward. Dividends and subsistence rent aren't taxed again, so rent goes untaxed until M05 decides land rent.

> **Decided 2026-11-13:** yes.

**Q87. Capacity decay before investment (step 7).** The old downsizing was switched off along with investment, because nothing could rebuild what it shed.
*Recommend:* build decay and test it in the simulator, but gate it behind `global.eco_investment_enabled` until M09. It applies to buildings only: an RGO's size stays tied to its deposits until M06.

> **Decided 2026-11-13:** yes.

**Q88. Owner slices before companies (step 4).** No companies exist in play, because founding is gated off, and M10 rebuilds companies on the MVP.
*Recommend:* M04 builds each sector as the generic owner's slice (the sector minus company-held size), with room for company slices but no code for them. M10 ports the MVP onto it.

> **Decided 2026-11-13:** yes.

**Q89. Per-state goods figures once the state-industry is slim (step 3).** Slimming drops each state-industry's per-good arrays (`production@<industry>^i`, `input_amount@<industry>^i`). Two things are built from them: each state's GDP, Σ (`production@<good>` − `demand_input@<good>`) × price, and the market screen's five biggest producing and consuming states per good. National supply and demand could come from the sector records instead.
- (a) Keep per-state goods totals. Each state-industry still adds its goods into its state's `production@<good>` and `demand_input@<good>` once a month, but stores no arrays of its own. Everything that reads them keeps working.
- (b) Drop them. State GDP becomes Σ (revenue − input cost) over its industries, the same number, and national supply and demand come from the sectors. The market screen lists producing countries only, or works out its states when it opens.

*Recommend:* (a). Since the market now adds up each state once a month instead of five times, the per-good loop is cheap, and it keeps the market screen and the GDP as they are. (b) saves about 45 variables per state.

> **Decided 2026-11-13:** (b), not as recommended. Iterating over every good for every state is the cost to cut. State GDP is each industry's value added (revenue less goods bought), summed per state. The market loses its per-state lists, which only partly worked; the sectors list their biggest states instead.

**Q90. Which per-industry figures stay stored (step 3).** The industry tooltips show revenue, expenses, payroll, maintenance, profit, profitability, productivity, jobs per class and the goods made and used. `sectors_update` adds up revenue, inputs, payroll, maintenance and employment from what each state-industry stores, rather than inside `industry_update`, because content, construction and the GUI also run `industry_update` mid-month.
- (a) Keep the money figures (revenue, input cost, payroll, maintenance, profit and margin) and employment per class. Drop the rest (jobs available, the payroll multiplier, the transport maxima, `asset_value@`, `productivity@`), working them out in the scripted localisation when a tooltip needs them.
- (b) Keep only the spec's list (size, employment, PM/AM, ownership, a trailing margin, construction state), and work every money figure out on demand. `sectors_update` would then add up during the state loop, and mid-month recomputes would need a guard against double counting.

*Recommend:* (a). About ten variables per state-industry, and the national accounts stay correct whatever calls `industry_update`.

> **Decided 2026-11-13:** keep only what calculations need, where dropping it would cost performance. Anything only the localisation reads goes, and the scripted localisation works it out. Something that has to be worked out anyway can be stored.

**Q91. National sector figures for the UI.** The national sector screen should show most of what the state-industry tooltips show, plus the sector's own accounts. Most of it is stored or derivable already. Six things aren't (the gaps in the M04 file's "National sector UI" section): jobs and employment per class, the method mix, goods used per good, transport, construction under way, and reserves. Q90 would have the localisation work them out, but at national level that means looping over every state for every figure each frame the screen shows. A screen with 30 sectors would loop every state and industry thousands of times a second.
- (a) Store them monthly in the passes that already visit every state-industry (`sectors_update`, `national_market_states_update`). That's about ten values and four short arrays per sector, and a few additions per state-industry a month. Gap 3's arrays would replace `method_scale@`, since they hold the same sums split by sector.
- (b) Work them out in the scripted localisation by looping over the country's states when the screen shows them. Nothing is stored, but every visible figure loops every state each frame.
- (c) Store the cheap sums (gaps 1, 4, 5, 6) and leave the method mix and goods used (gaps 2 and 3) to the localisation.

*Recommend:* (a). By Q90's own test (performance) these belong in storage at national level. They're cheap to add up in passes that already run, and costly to rebuild in the GUI.

> **Decided 2026-11-13:** (a).

---

## Land and subsistence follow-ups (raised 2026-11-14, M05)

These came out of M05's baseline (`redux-eco-sim/runs/m05_base`, and a month-12 dump). Strat answered Q92–Q95 on 2026-11-14.

**Q92. Land can't lift peasants off wealth 1.** Under Q25's formula, land beyond carrying capacity adds nothing, so even unlimited land only raised East Anglia's peasants from 75% to 82% of what their wealth-1 basket cost (the median state from 75% to 79%). The squeeze was pricing: their income counted the 80% of their output they eat at base price, but their basket charged all of it at market price. At ENG's month-12 prices the wealth-1 basket cost 0.245 per K pops, against 0.100 at base prices (food 2.1× base, fiber 4×, wood 2.6×).
- (a) Charge the home-grown share of the peasant basket at base price, as their income counts it. Peasants then feel market prices only on the 20% they buy.
- (b) Value all subsistence output at market price on the income side instead.
- (c) Keep the pricing and raise the subsistence yield in the sheet (pm_subsistence_farming's output, 0.15 to about 0.22).
- (d) Leave it for M14.

*Recommend:* (a). It's consistent, leaves GDP alone, and matches §25's partial market participation.

> **Decided 2026-11-14:** (a).

**Q93. The fallback for arable land.** Half returns past carrying capacity (Q25) replace the old 70%. Under the fallback (`arable_land = workforce / 20 + 1`), 44.5% of the world's peasants were past it, so world subsistence output would fall about 10%.
- (a) Keep workforce / 20 + 1.
- (b) workforce / 15 + 1: world subsistence output stays flat (99.4% of M04's).
- (c) workforce / 10 + 1: fallback states hold about all their peasants, and output rises 15%.

*Recommend:* (b), which meets M05's Done-when.

> **Decided 2026-11-14:** (b).

**Q94. Which modifiers count as yield technology.** Q25 has technology raise carrying capacity only, at a fixed yield per peasant. Two modifiers touched subsistence: the PM throughput factor on `pm_subsistence_farming`, where technology modifiers go when they're re-added, and `subsistence_farm_output_factor`, which ideas and laws use (+10% from generic ideas, −5% to −25% from some economic laws).
- (a) PM throughput (technology) raises K, and `subsistence_farm_output_factor` (ideas and laws) scales the yield per peasant.
- (b) Both raise K.
- (c) Both scale the yield.

*Recommend:* (a), so existing content keeps its effect.

> **Decided 2026-11-14:** (a).

**Q95. What land quality scales.** Land quality multiplies carrying capacity. Should it also scale commercial farms' output in the state?
- (a) K only for now, and farms when M09 needs states to compete for farm investment.
- (b) Farm output too.

*Recommend:* (a).

> **Decided 2026-11-14:** (b), not as recommended. A farm's output in a state is multiplied by its land quality, from the same inputs.

---

## Resources follow-ups (raised 2026-11-14, M06)

These came out of reading the deposit code for M06. Baseline: `redux-eco-sim/runs/m06_base` (`world_1857_eng`, 60 months, `--watch-file watches/m06.txt`). Today an RGO's size is the state's HOI4 resource count (`update_base_resource_count` reads `resource@`), known reserves exclude the worked deposit, and startup rolls potential reserves at random.

**Q96. Content that adds HOI4 resources.** Content grows RGOs with vanilla `add_resource`, because the economy reads the state's HOI4 resources: 536 live calls, in focuses (214), decisions (196) and events (126, of which 60 are the dated discoveries in `_eoanbsys_resource_deposits.txt`). 29 remove resources, and 105 use the country-scope form with `state =`. Once the economy stops reading HOI4 resources, these calls would give the army free resources on top of `resource_trade`, and the economy would never see them.
- (a) Convert them by script to the economy's wrappers, one for one: adding becomes `add_x_deposit` (worked size, with known deposits raised to match), and removing becomes `remove_x_deposit`. Content keeps doing what it does today.
- (b) Convert them to known deposits, so content finds deposits and investment works them. Nothing invests until M09, so they'd sit idle until then.
- (c) Leave them until M14.

*Recommend:* (a). M09 or M14 can turn some of them into known deposits once investment exists.

> **Decided 2026-11-14:** (a).

**Q97. Which goods are RGOs.** All 32 goods are RGOs, services and computers included, because all of them were HOI4 resources. On the old map 15 manufactured goods had RGOs (textiles 156 levels, steel 28, consumer goods 2), and content adds them about 70 times (textiles 37, steel 18). Deposits make no sense for them, and each has its own factory.
- (a) Leave the list alone. The deposit code works on any RGO, so nothing breaks.
- (b) Drop the 15 manufactured goods (steel, tools, machinery, plastics, composites, electronics, portable power, consumer goods, textiles, vehicles, appliances, computers, electricity, services, entertainment) from the RGOs. Under Q96 (a), content that adds them gets the matching factory instead, at the same number of jobs (textiles 10 becomes textile mill 4). A factory needs its technology and a free industry slot, so such a reward can fail where the RGO wouldn't have. Their RGO rows in the sheet become unused.

  The RGOs left are wood, coal, iron, copper, valuables, oil, rubber, aluminum, tungsten, chromium, titanium, silicon, rare earths, chemicals (nitrates, guano and sulphur: 983 levels on the old map), and the gathered farm goods food, fiber and luxuries.

*Recommend:* (b).

> **Decided 2026-11-14:** (b).

**Q98. Does deposit quality scale inputs?** Q29 has quality multiply throughput, not jobs. In the code, throughput scales inputs and outputs together, while land quality (Q95) scales output only, from the same inputs. The spec's formula puts quality on output.
- (a) Output only, like land quality: a richer seam yields more from the same tools and workers.
- (b) Inputs and outputs: quality then raises revenue and input costs together.

*Recommend:* (a). It makes good deposits pay better, which M09's investors should see.

> **Decided 2026-11-14:** (a).

**Q99. Prospecting until M09.** Today the state screen's Prospect button starts a government-paid search that resolves the next month. A normal find moves a random amount of potential into known. A major find adds known deposits *and new potential from nothing*, and fires an event for the player. The amounts are sized by the good's price, and the cost (£1M to £10M) rises as more of the state's deposit is found.
- (a) Keep the button as the only way to prospect until M09. A find moves a random 10–30% of the remaining potential into known, scaled by prospecting ability. A major find (a chance that falls as more is found, as now) moves 50–100% and fires the event. Nothing comes from nothing, since potential is the geology history sets (Q28). The cost stays as it is.
- (b) Keep today's rolls, pointed at the new variables, finds from nothing included.
- (c) Switch prospecting off until M09.

*Recommend:* (a).

> **Decided 2026-11-14:** (a). Strat may rework prospecting later: many deposits were found much later than 1857, and Victorian prospecting was mostly looking around and guessing, so modern deposits shouldn't be within reach early. That's in the backlog.

**Q100. Where potential deposits come from before M14.** Startup rolls random potential reserves: every state with a worked deposit gets some of that good, and every state on the `has_coal_desposits`, `has_oil`, `has_tungsten` and `has_chromium` lists gets some of that good. ENG's coal sector starts with 417 levels no history set, and runs and saves differ by the roll.
- (a) History only. Startup sets nothing, so until M14 only the test blocks have deposits. `_init_resources` is deleted. The state lists stay, since content uses them and M14 can build history from them.
- (b) A fixed fallback, like M05's land: states on the lists get a set amount of potential unless history sets it.

*Recommend:* (a). Unlike land, nothing breaks without potential: prospecting just has nothing to find.

> **Decided 2026-11-14:** (a). The random rolls were a stopgap.

**Q101. The old history setup file.** `_economy_states_setup_rework.txt` (`set_historical_state_deposits`) has never been called: `_reset` comments it out. It holds arable land, deposits (wood, coal, iron, luxuries, fiber, food, valuables) and a soil-quality modifier for 108 US states. M05's land quality replaced the soil modifiers, and nothing else uses them.
- (a) Delete the file and the five `soil_quality_*` modifiers, and note in M14's file which commit has the data.
- (b) Keep it as reference until M14.

*Recommend:* (a), under Q4.

> **Decided 2026-11-14:** (a).

---

## Infrastructure follow-ups (raised 2026-11-14, M07)

These came out of M07's baseline (`redux-eco-sim/runs/m07_base`, and `runs/m07_rail_pre`, the same code with test railways and ports). Strat answered Q102–Q105 on 2026-11-14.

**Q102. The spare-capacity bonus.** When transport supply S covers demand D, Infrastructure Efficiency is 1 + 0.2 × (1 − D/S), and 1.2 with no demand. S includes the supply every state gets from its population, so Cornwall, with no industry, gets 1.20, and every British test state gets 1.10–1.18 without railways. M07's plan called that a free bonus, to be scaled by built supply or dropped.
- (a) Only built supply earns the bonus: the bonus × the share of S from railways, ports and local modifiers.
- (b) Drop the bonus.
- (c) Scale the bonus by built supply per head against a reference level.

*Recommend:* (a).

> **Decided 2026-11-14:** none of them, not as recommended: keep the bonus as it is. It isn't a problem. The point is that states with excellent infrastructure get a bonus, and that can mean populous states. Strat never raised the "free bonus": an agent noted it in segment 04 (2026-10-30), and the plan reorganisation copied it into M07 as if decided. Follow-up: Q103.

**Q103. A cap on supply from population (Strat's idea, from Q102).** Supply from population is pops × `global.base_infrastructure_per_pop` (0.0055) × (1 + road techs). London (3,883K) gets 34, but China's biggest states (20,000–26,000K) get 140–230, six times London. Roads only carry so much freight, and density matters for industrialisation, as in Victoria III.
- (a) Cap it after roads: min(pops × 0.0055 × (1 + roads), the cap). Roads raise the rate per head, and only cap modifiers raise the cap.
- (b) Cap it before roads, so road techs raise the cap too.
- (c) Not now.

*Recommend:* (a), with a cap of 40, just above London, so no British state changes and about 50 states (mostly China and India) are capped.

> **Decided 2026-11-14:** (a), with both an absolute modifier and a relative factor on the cap, the absolute one first: cap = (`global.base_infrastructure_cap` + `base_infrastructure_cap_modifier`) × (1 + `base_infrastructure_cap_factor`). No tech grants either yet; M14 assigns them.

**Q104. How ports are paid for shipping.** Shipping capacity is one pool per market (100, plus convoys, plus every member's ports), and weekly trade measures how much of it is used. Traders pay a flat shipping price of 1 per unit used. Ports are paid their whole shipping capacity at their state's railway rate, whatever the use.
- (a) Ports' rate = the market's shipping usage, clamped 0.25–2 like the railway rate. Traders keep paying 1.
- (b) Ports' rate = exactly the usage: ports get what traders pay, split by capacity.
- (c) The shipping price itself follows usage, clamped: traders pay it per unit of shipping used, and ports are paid it per unit of capacity.

*Recommend:* (a).

> **Decided 2026-11-14:** (c), not as recommended.

**Q105. A port's local transport.** 23% of a port's shipping capacity also counts as transport supply in its state (`global.port_transport_share`), and isn't paid on top of its shipping ("paid once").
- (a) Pay it at the state's transport rate, as railways are paid.
- (b) Don't pay it.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

## Manufacturing Base follow-ups (raised 2026-11-14, M08)

These came out of M08's code reading, against the baseline `redux-eco-sim/runs/m08_base`. Strat answered Q106–Q113 on 2026-11-14. With them came two instructions that weren't questions:
- **Contract cost:** "the value of each Manufacturing Base". Q113 then set it at 100 a factory.
- **The military resource scale:** a resource in the production screen is a tenth of an economy unit. Equipment resource costs are ×10, except ships, whose hull and module costs are only ×2: ships cost far too much *money* through procurement. Military production's demand and procurement cost count each production-screen resource as 0.1 of the good. Only a share of a country's resources reaches the production screen, set by its economic mobilisation law, and that share shows above the screen's resource grid (Q109).

**Q106. Idle factories.** If each factory in use costs the base-price output it stands for, contracting all of them costs the whole manufacturing output at base prices: £0.90M a month for ENG's test industries, against £0.83M of arms, civilian and dockyard payroll today (£3.3M at market prices).
- (a) The contracted shares can add up to less than 100%. Idle factories cost nothing and give no HOI4 factory.
- (b) Always 100%.
- (c) Every factory contracted, each at a share of its value.

*Recommend:* (a), with the AI at 100%.

> **Decided 2026-11-14:** (a), and not merely allowed: idle should be the norm. Most countries contract under 10%, and the AI must not contract 100%. ENG's figure looks fine now only because its GDP is mostly subsistence; once manufacturing is a third of GDP, contracting it all would be absurd. Follow-up: Q110.

**Q107. The default split (the AI's, and the player's starting point).**
- (a) Each mobilisation law sets military and naval shares through modifiers, and civilian takes the rest.
- (b) One fixed split for everyone.
- (c) Each country's 1857 history mix, in its history file.

*Recommend:* (a).

> **Decided 2026-11-14:** (b), not as recommended: 20% civilian, 50% military, 30% naval, of the contracted factories.

**Q108. Content that adds on-map factories.** `add_building_construction` adds factories 411 times in 113 files (52 focus, 45 decision, 13 event and 3 effect files), and 44 calls already use `add_offsite_building`.
- (a) Offmap factories of the same type and level, outside the economy.
- (b) A matching manufacturing industry in the state, sized to the same Manufacturing Base.
- (c) A permanent national bonus to the Manufacturing Base, split and contracted like the rest.

*Recommend:* (a).

> **Decided 2026-11-14:** (c), not as recommended. Its size is Q111.

**Q109. Mobilisation shares.** The share of a country's resources the production screen gets, by economic mobilisation law: undisturbed isolation, isolation, civilian economy, low, partial, war economy, total mobilisation. With the scale above, at share s land equipment is 1/s times as resource-constrained as today, and ships 1/(5s) times; the money cost per unit made doesn't depend on s.
- (a) 10 / 15 / 20 / 30 / 45 / 60 / 80%.
- (b) 5 / 7.5 / 10 / 15 / 25 / 40 / 60%.
- (c) 20 / 25 / 30 / 40 / 60 / 80 / 100%.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q110. The contracted share (from Q106).** The share of the Manufacturing Base a country contracts, which Q107's split then divides.
- (a) By mobilisation law, 3 / 4 / 5 / 7.5 / 10 / 15 / 25%, so the AI contracts more at war.
- (b) Fixed 10% until the player changes it.
- (c) Fixed 5%.

*Recommend:* (a).

> **Decided 2026-11-14:** (b), not as recommended. The AI never changes it.
>
> **Amended 2026-11-14 (after playtesting, Q114):** the economic mobilisation law sets the share, for the player and the AI alike.

**Q111. The size of a content bonus (from Q108).** At a contracted share near 10%, one factory of base is a tenth of a factory in use.
- (a) +N ÷ the default contracted share, so a reward still gives about N factories in use at the default.
- (b) +N, as written.
- (c) +N contracted factories, outside the share.

*Recommend:* (a).

> **Decided 2026-11-14:** (a): a reward of N factories adds 10N to the Manufacturing Base.

**Q112. Where the player sets the contracted share and the split.** UQ9 puts it on Sectors, which isn't built.
- (a) A popup opened from the production screen, which U2's Sectors strip opens later.
- (b) Defaults only until U2.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).
>
> **Amended 2026-11-14 (Q114):** the law sets the share, so the popup sets only the split.

**Q113. What the Manufacturing Base is, and the cost of a factory.** Q64 derives the base from real output at base prices, ÷ a constant per factory that's also a factory's monthly contract cost.

> **Decided 2026-11-14:** a contracted factory costs 100 (£0.1M) a month. The base is the **total size of the country's manufacturing industries**, not their output, which amends Q64: at a constant of 100, a British economy of £100k a month with a third of it manufacturing would have a base of about 330, and output-based bases scale too hard. Size scales more gently, and it's more intuitive: the state contracts factories that exist.

**Defaults taken without a question** (raise any of them to change it):
- The manufacturing industries are the Factories category (`global.building_type` 5), all 17 of them, power plants and synthetic refineries included.
- A country without a coastal state gives its naval share to the military, since dockyards are no use to it.
- The 44 content calls to `add_offsite_building` become Manufacturing Base bonuses too (Q108, Q111), so the economy owns every offmap factory.
- The 303 history factories are commented out in place, as the map strip did, so M14 can read them.
- `arms_factory_productivity_modifier`, `industrial_complex_productivity_modifier` and `dockyard_productivity_modifier` only fed the government buildings' revenue. They're deleted, with their 56 uses in ideas, a trait and technologies.

## Manufacturing Base playtest follow-ups (raised 2026-11-14, M08)

Strat played M08 on the USA, whose economy is back on the map, and found the contracts too easy to swing: a player could contract everything for military production at once, so the North could bully the South just by slamming on the gas. Two instructions came out of it:
- **The law sets the contracted share**, not the player: Civilian Economy 10%, Early Mobilization 20%, Partial Mobilization 30%, War Economy 40%, Total Mobilization 50%. This amends Q110 and Q112.
- **The factory counts are targets.** HOI4's factories move toward them gradually: increases slowly, decreases faster, dockyards especially slowly, by at least one factory a month.

**Q114. The isolation laws' shares.** The instruction left out Undisturbed Isolation and Isolation.
- (a) 5% for both, below Civilian Economy, like the laws' other penalties.
- (b) 10%, the same as Civilian Economy.
- (c) Undisturbed Isolation 0%, Isolation 5%.

*Recommend:* (a).

> **Decided 2026-11-14:** (a). The seven laws carry a `manufacturing_contract_share` modifier: 5 / 5 / 10 / 20 / 30 / 40 / 50%.

**Q115. How fast the factories move.** Each month a factory type moves at least one factory, and never past its target. The examples are a switch from Civilian Economy (10%) to War Economy (40%).
- (a) Close part of the gap: civilian and military factories close 10% of it each month, dockyards 4%, and cuts 25%. Half way in 7 months and 90% in two years; dockyards half way in 17 months; cuts half way in 2.5 months.
- (b) Grow from what's there: 5% of the current count a month (dockyards 2%), and cuts 20%. Quadrupling takes 28 months (dockyards 70), so big countries grow faster in absolute terms.
- (c) A fixed pace: each month a type grows by 2% of the base times its split (dockyards half that), and cuts go 4× faster. 10% to 40% takes 15 months (dockyards 30), whatever the gap.

*Recommend:* (a).

> **Decided 2026-11-14:** (a). The rates are `global.manufacturing_growth_rate@<factory type>` (10, 10, 4) and `global.manufacturing_decline_rate` (25).

**Q116. Content's factory rewards (Q111) under the ramp.**
- (a) They move the target, and the factories follow at the usual pace. A +1 arrives the next month, since the smallest move is one factory.
- (b) They go straight onto HOI4's factories, and the ramp handles only law and split changes.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Defaults taken without a question** (raise any of them to change it):
- Startup puts every country's factories straight at their targets; the ramp starts with the first month.
- The ramp moves toward last month's targets (`*_monthly` runs before `_update`), so a law change starts to move factories a month later. Content and the split buttons change the targets at once.
- The contract cost is paid on the factories HOI4 has, not on the target.
- Content's bonuses still count at Civilian Economy's 10% (`global.manufacturing_contract_share_default`, renamed from `_start`), whatever the country's law.

---

## Investment follow-ups (raised 2026-11-14, M09)

Strat's M09 brief (2026-11-14) added a design for opportunities:
- **Each tier says how much investment it can absorb,** as a capital cost: for example, steel has £12M of Exceptional opportunities, £27M Good, £41M Fair and £18M Marginal, so it can absorb £98M.
- **Sectors target 80% utilisation.** Above it they expand toward the capacity they want.
- **Headroom is cheap:** physical limits, a coarse labour figure (unemployment plus about 3% of employment, divided by employment per level) and a construction limit (how much a sector will build at once in one state). Investable value = headroom × construction cost.
- **Order of funding:** sectors reinvest retained capital first, then the general pool funds what's left, then credit (M11). Everything is allocated before anything is committed, and a tier that can't be fully funded is funded pro rata (a £20M tier at 60% gets £12M).
- **Cost:** the capital requirement is the investment cost (the 25% start-up share). The sector pays construction from retained earnings, borrowing when it runs out until it hits a limit, and then cuts construction.
- **One resolution point:** construction is resolved once for all sectors, so the states are looped once.

Reading the code against it raised Q117–Q124, and the first simulator run Q125. Strat answered them the same day.

**Q117. Who pays the construction bill.** Under the brief, a project needs only its investment cost (25%) from a pool, and the sector pays the construction goods bill (the other 100%) from retained earnings. A sector new to the country has no earnings, so it would borrow its whole first plant, and the general pool would need only 25% to start it.
- (a) The brief's rule for a sector's own reinvestment. When the general pool funds a project, it puts the full cost (investment + construction) into the sector, reserved for that project's bills.
- (b) The brief's rule for every source. The borrowing limit counts what a sector is building, so a new sector can borrow its first plant's whole goods bill.
- (c) Every source commits the full cost up front, and nothing borrows until M11.

*Recommend:* (a). New sectors wait for real outside money (§13.3), and no pool spends more than it holds.

> **Decided 2026-11-14:** (a).

**Q118. Sector borrowing before M11 (contradiction with Q22).** Q22 said sectors don't borrow until M11. The brief has them borrow up to a point, then cut construction.
- (a) Debt without interest, like pops' debt before M11 (Q59). The limit is a share of the value of the sector's plants, built and being built. Over it, the sector's construction pauses (no goods bought, no progress) and it starts nothing new. Retained earnings repay debt first. M11 makes the bank the creditor and adds interest.
- (b) The same limit, but over it the newest projects are cancelled and what they spent is written off.
- (c) Construction pauses whenever capital runs out, until M11.

*Recommend:* (a).

> **Decided 2026-11-14:** (a). This amends Q22 for construction bills. Operating losses still come out of capital, then dividends.

**Q119. Labour headroom in peasant states.** Unemployment plus 3% of employment is 0 in a state with only peasants, which is most of the 1857 map, so no industry could ever open there. Peasants already join the working class when it's short of workers, at up to `arable_land` ÷ 10 K a month.
- (a) Add the peasants who could move in a month (the migration cap).
- (b) Count 3% of peasants, like the employed.
- (c) Keep the brief's formula.

*Recommend:* (a).

> **Decided 2026-11-14:** not as recommended: unemployed + peasants + 3% of employed, in the working and middle classes.

**Q120. The 80% rule and the construction limit.**
- (a) A sector expands while its target utilisation is above 80%. Each state-industry may build up to size × (its utilisation ÷ 80% − 1), less what it's already building, so at 100% it adds 25%. That's the per-state construction limit. A new state or a new sector starts with one level.
- (b) 80% only switches expansion on, and each project is capped at a fixed share of size (say 25%, at least one level).

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q121. Indivisible projects.** PM and AM upgrades and prospecting can't be funded partially: a plant can't retool 60% of itself.
- (a) In each tier, indivisible projects are funded whole first, in the order found, and expansions share what's left pro rata. Upgrades draw only on the sector's retained capital (Q38). Prospecting draws on the RGO sector's capital, then the general pool (Q30).
- (b) Each goes ahead with probability equal to its tier's funded share.
- (c) Expansions are funded first, pro rata, and indivisible projects get what's left.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q122. Government money (Q51, and the UI plan's M09 budget lines).** The UI plan gives M09 a Development fund line (into the general pool) and an Infrastructure line (railways and ports, which lose money until Q31 gives their pay a payer, so private capital never builds them). The Budget tab (U1) isn't built.
- (a) Both as budget lines set by an effect, at 0 for everyone, the AI included, until U1 adds the controls. The development fund feeds the general pool. Infrastructure funds railway and port opportunities in states short of transport, whatever their ROI.
- (b) The development fund only. Infrastructure waits for U1.
- (c) Both wait for U1. The government invests through content and the state screen's Construct buttons, as now.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q123. Company projects.** `companies_select_project`, `companies_project_update`, `companies_fund_project` and `companies_drop_project` score projects with the old opportunity functions that M09 deletes, and they're switched off along with investment.
- (a) Delete them now. Ownership and dividends stay, and M10 lets company capital fund opportunities through M09's tiers.
- (b) Keep them, and the old scoring functions they call, until M10.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q124. The old investment screen.** `population_economy_window` lists the old investment opportunities and national opportunities, and its buttons call the old effects. Sectors (U2) will show the new tiers.
- (a) Remove both blocks. A console effect in `_economy_debug.txt` logs each sector's tiers, pools and projects for in-game checks until U2.
- (b) Replace the old list with a simple per-sector tier table now.

*Recommend:* (a).

> **Decided 2026-11-14:** (a).

**Q125. Pro rata funding spreads capital too thin (raised by the first simulator run).** ENG's capital, about £0.9M a month, faced about £48M of opportunities, so pro rata funding gave every project about 2% of its headroom. New plants opened at 0.06–0.27 of a level, and each tiny project held its plant for its whole 15–30 month build, since a project takes as long whatever its size and nothing is added to a project under way.
- (a) Pro rata by sector. Each sector gets the same share of its tier's value (60% of steel's £20M is £12M). Within the sector, the money funds whole projects in the order found, and only the last one is partial, if at least 0.1 levels. Unspent money stays where it came from.
- (b) Pro rata across every opportunity, but a project starts only if its share is at least 0.1 levels, and the rest of the money waits for next month.
- (c) Keep tiny projects.

*Recommend:* (a).

> **Decided 2026-11-14:** (a). The minimum is `global.investment_min_project`.

**Strat's addition (2026-11-14):** a state-industry with construction under way gets no new expansion opportunity, since adding to a project only delays its completion. This is the spec's one project per state-industry at a time (§13.5).

**Defaults taken without a question** (raise any of them to change it):
- One opportunity per state-industry a month: whichever pays better of an upgrade and an expansion, and nothing while the state-industry is building or retooling. (Until 2026-11-15 an upgrade was looked at first, and Strat's July 1857 save showed a Marginal upgrade taking an Exceptional expansion's place.)
- ROI is a year's operating profit over the full cost of a level (construction plus investment cost). An existing state-industry uses its trailing margin × last month's revenue. A new state or a new sector is worked out from the PM/AM cache at the sector's newest methods, with the state's wage, Infrastructure Efficiency and quality, at its target utilisation.
- The tiers' money is capital cost (headroom × construction cost), as in the brief. Retained capital pays 25% of it, and the general pool pays 125% of it (Q117).
- Opportunities are found in the state loop, from last month's accounts. They're funded and started the same month, after `sectors_update`, so the money matches exactly.
- The greenfield search is a short country list: sectors that want to expand, and, when the general pool can afford a first plant, the best few sectors new to the country. Small countries get a shorter list. Each sector gets its best state, so at most one new establishment a month (§13.5).
- Retained earnings move a share into the general pool through a new `sector_capital_mobility` modifier. Until the financial-system laws are in play, that's the base value in `_economy_setup.txt`, and M13/M14 set each law's value (§34 leaves the shares to tuning).
- Capacity decay (Q87) is switched on, and `global.eco_investment_enabled` is deleted with the old system (Q4).

## Investment playtest follow-ups (raised 2026-11-15, M09)

**Q126. A minimum investment that falls with time (Strat, 2026-11-15).** Strat: "Maybe no investment should happen until after a point. Like they catalogue when their last investment was (probably comparing via year*12+month value), and the longer it's been the more willing they are to dump money in. It might start at enough for 1.0 size, then decrease by like 0.1 a month until a min of 0.1. This should probably also account for available capital." A build takes the same 15–24 months whatever its size, so today's harm is a 0.1-level sliver that holds its plant for a whole build. Four questions:
- **What must reach the minimum:** (a) only partly funded projects. A project the money funds whole goes ahead at any size, since under the 80% rule it's all its plant can take. (b) Every project, which makes small plants in a busy sector wait as long as the sector keeps starting projects elsewhere.
- **Whose clock:** (a) per sector, its last start anywhere in the country. (b) Per country. (c) Per state-industry, which would only reach first plants, since a plant's clock runs down during its own build.
- **At game start:** (a) every clock starts at game start, so the first months need full levels. (b) As if long ago, at the floor.
- **Available capital:** the minimum is checked against the money in hand, the sector's capital plus its share of the pool. Pool money a sector declines (a) goes to the tier's other declined projects in the order found, and what's still left waits for next month instead of funding a worse tier; (b) waits in the pool; (c) falls through to the next tier, as before.

*Recommend:* (a) for each.

> **Decided 2026-11-15:** (a) for each. The minimum is `global.investment_min_project_start` (1) levels in the month after the sector's last start, falling `global.investment_min_project_step` (0.1) a month to `global.investment_min_project` (0.1).

**Defaults taken without a question** (raise any of them to change it):
- The clock is a month index, `global.years_passed` × 12 + `global.month`, kept in `sector_last_investment@`. It reads 0 until the sector's first start, which is game start.
- Only expansions and new plants start the clock again. Upgrades, prospecting and infrastructure are exempt from the minimum and leave the clock alone.
- Each sector's minimum is set once a month, before funding (`sector_investment_min@`), so a sector can start several projects in the month it invests.
- Pool money a tier declined also isn't used by a lower tier's prospecting that month.

## Companies follow-ups (raised 2026-11-16, M10)

On 2026-11-16 Strat added [Company_System_Design.md](Company_System_Design.md), the summary of a fuller company design conversation. It's older than the spec, so where it disagrees with the spec, the milestones or the decisions above, they win. Most of it goes beyond M10's minimum, and Strat said M15 can be split. Reading it and the MVP (`_economy_companies.txt`) against M04 and M09 raised Q127–Q143.

The simulator baseline is `redux-eco-sim/runs/m10_base` (`world_1857_eng`, 60 months, `--watch-file watches/m09.txt`). `runs/m09c` no longer compares: the 1857 population fix (`b82b27f17`) changed startup, and ENG's GDP is 4% lower from the first tick.

**Q127. Splitting the companies work after M10.** The design document adds to M15's list: buybacks, creditor equity sold back over 12–36 months, reputation penalties for repeat bankruptcies, mergers and acquisitions that companies start themselves (horizontal, vertical, hostile takeovers), secondary departments unlocked by R&D or a large investment, nationalising a branch, profit repatriation, concessions, lobbying and funding interest groups, and state-issued monopolies. That's too much for one milestone.
- (a) Keep one M15.
- (b) Three milestones, all after M13 and before M14:
  - **M15, shares and capital markets:** shares and the four ownership buckets, equity issuance, valuation and the stock market, bubble risk, buybacks and treasury stock, buying a stake, and reorganisation with creditor equity. It needs M11's bank and M13's insolvency laws.
  - **M16, company strategy:** behaviour states and complacency, departments, R&D, vertical and horizontal integration, and mergers and acquisitions, which are priced from M15's valuations.
  - **M17, branches and influence:** branches abroad under the foreign direct investment law, nationalising a branch, repatriation, concessions, lobbying and interest groups, and state-issued monopolies. It also needs the politics rework's interest groups.
- (c) Two: M15 as in (b), and one milestone for the rest.

*Recommend:* (b). Each builds on the one before.

> **Decided 2026-11-16:** (b).

**Q128. Where the design document differs from the current plan.** Defaults, unless Strat says otherwise:
1. **Private companies raise capital from "retained earnings only" (§4).** Default: that means no shares, and every company can borrow (spec §2.3 and §19.2, M11). See Q131.
2. **HQ limits:** §1 allows one HQ per state, §9 one company per industry per state, and the MVP any number. See Q138.
3. **Behaviour (§8):** "Complacent" is a mode there. The notepad and the UI plan (UQ12) have five behaviour states (rapid growth, monopolisation, expansion, optimisation, crisis management) and complacency as a separate 0–100 figure. Default: the notepad's.
4. **SOEs and complacency:** §8 has SOEs resist complacency, while the notepad has state backing generate it. Default: the notepad's, with §4's lower SOE efficiency.
5. **Reorganisation's figures (§11):** a 35–60% valuation hit (the notepad says 25–50%), 15–40% of non-core assets sold, and 20–50% of the equity to creditors. Default: starting ranges, tuned in M15.
6. **Who holds private shares (§2):** the general pool and the HQ state's upper class. This answers M15's first open question. Default: yes.
7. **The foreign investment law (§7):** four levels, with exclusive economic zones as a decision. The politics rework's `foreign_direct_investment_tokens` has five, ending in `law_foreign_concessions`. Default: the code's five, with concessions standing for the chartered zones.
8. **Mergers (§13):** companies merge and acquire on their own from 1857. M15's file leaves mergers to content (Q51), but Q51 was about the player's controls. Default: company-driven mergers and acquisitions go in M16 (Q127), and the player's force-merger and block-merger controls stay content.

*Recommend:* these defaults.

> **Decided 2026-11-16:** the defaults, except the second, not as recommended: keep the MVP's rule. Any number of companies may have their HQ in one state, and a country may have several companies in one industry, though founding discourages that (Q144). Strat limited it in the design document for architectural reasons that the MVP showed weren't real. On the sixth, the MVP already pays a company's dividends to its HQ state's upper class. On the seventh, concessions came after the design document, since nothing let a foreign power hold concessions, where its companies may dominate local ones.

**Q129. A company's own accounts.** Today a company is paid its size's share of its sector's dividends, after the sector has kept its retained share, and keeps 30% of that (`global.company_retention_factor`). So it never sees its own profit or pays its own tax, its slice's retained earnings become the generic owner's capital, and a bonus of its own would be averaged across the sector.
- (a) Each owner keeps its own accounts. A company's revenue, inputs, payroll and maintenance are its holdings' shares of each state-industry's figures, at its own bonuses (Q130), so it feels the local wage, Infrastructure Efficiency and quality where it works (§19). The generic owner's accounts are the sector's less its companies'. A company pays corporate tax on a positive profit (Q86), keeps a retained share in its treasury, and pays the rest to its HQ state's upper class. A loss comes out of its treasury, then becomes debt (Q131). None of its retained earnings go to the general pool through `sector_capital_mobility`.
- (b) Keep the MVP's share of sector dividends.

The retained share would be the sectors' (`global.sector_retained_share`, 0.3, scaled by incentives, Q39) until M16's behaviour states set it per company.

*Recommend:* (a), at the sectors' 0.3. A company then differs from the generic owner by its bonuses, by keeping all of its capital, and by its debt, which is §19.1's competition.

> **Decided 2026-11-16:** (a). Strat: each industry's output and inputs reach the country level, each company applies its own bonuses to its own share, and the industry's actual figures are recombined from its owners'. It's as if each owner had its own copy of the industry in the state, all sharing one workforce.

**Q130. Company bonuses before departments and R&D.** Each plant has one PM and AM (Q19), so a company can only earn more than the generic owner through bonuses. Departments and R&D come in M16, and M10's own goal has market share following from compounding profit.
- (a) Every company gets a base bonus in its primary industry, `global.company_throughput_bonus` (say +10% throughput), on its own slice. History and content can give a company more, through its own throughput, output and input factors, which R&D will raise later.
- (b) Only what history and content give each company.
- (c) No bonuses in M10, only the plumbing, tested with a debug bonus.

In each case a plant's output and inputs scale by its owners' bonuses, weighted by size, and each owner's revenue and inputs are its own slice at its own bonus. Payroll and maintenance follow size, as now.

*Recommend:* (a). Without one, a company is only a pile of capital, and the test companies couldn't gain share.

> **Decided 2026-11-16:** (a). In Strat's tests before the rework, companies bought out whole sectors even without bonuses, but they should have an advantage.

**Q131. Company debt before M11.** Sectors borrow without interest for construction bills, up to `global.sector_debt_limit` (0.5) × the value of their plants, and then pause their construction (Q118). Their operating losses come out of capital, then dividends. If companies couldn't borrow, as the design document's "retained earnings only" could be read (Q128), nothing could make one fail before M11.
- (a) The sectors' rule, and an operating loss beyond the treasury also becomes debt. M11 makes the bank the creditor and adds interest.
- (b) No company borrowing until M11. Construction pauses when the treasury runs out, and losses beyond it come out of the HQ's dividends.
- (c) (a), with a higher limit for companies.

*Recommend:* (a). Debt from losses is what makes a company fail (Q140), and a shared limit keeps companies and sectors comparable until M11 prices the risk.

> **Decided 2026-11-16:** (a).

**Q132. What a company invests in, and with whose money.** M09 funds each tier from sector capital and the general pool, and everything built belongs to the generic owner. A start the company pays for sets it as financer, so the new size becomes its holding.
- **What:** (a) any expansion, new plant or prospect in its primary industry, anywhere in the country, including a generic or shared plant, where the new size becomes the company's slice; (b) only plants it already holds, and new plants; (c) only plants it holds.
- **When:** in each tier, companies fund before the sector's capital and the general pool, oldest company first. Q126's minimum applies to each company, with its own clock.
- **Money:** its treasury pays the investment cost (25%), and the construction bills come from the treasury, then debt (Q131), as with a sector's own reinvestment (Q117). The general pool doesn't put money into an existing company until M15's equity issuance. Founding (Q136) is the one time it does.

*Recommend:* (a), first in each tier, with that money. Companies then take the best opportunities in their industry, which is how a well-run one gains share. Since a state-industry has only one project at a time (§13.5), they crowd out the generic owner where they're active.

> **Decided 2026-11-16:** (a).

**Q133. Upgrading a shared plant.** A plant has one PM and AM (Q19), so an upgrade upgrades every owner's slice, and the MVP left open who pays. `retool_industry_no_update` also still reads the old financer convention, where a company was below 0.
- (a) Pro rata: each owner pays its share of the retooling cost from its own capital (sector capital for the generic owner, the treasury for a company), and the upgrade goes ahead only if every owner can pay (Q121's all-or-nothing rule).
- (b) The largest owner decides, and pays it all.
- (c) Pro rata, with the largest owner covering what a smaller one can't.

*Recommend:* (a). Nobody pays for another owner's slice.

> **Decided 2026-11-16:** (a).

**Q134. When a company's capacity shrinks.** Decay reaches only the generic share ("companies decide for their own"), but nothing decides, so a company's loss-making plants never shrink. Every other removal (content's `remove_x_industries`, the generic share's decay, conquest) takes size without touching `owner_sizes@`, so holdings can add up to more than the plant. That's the MVP's known gap.
- (a) Decay reaches every owner's share alike, by the plant's trailing margin. Any other removal comes out of the generic share first, then out of the companies pro rata.
- (b) Companies never decay until M16's optimisation behaviour closes plants. Other removals as in (a).
- (c) Every removal, decay included, comes out of all owners pro rata.

*Recommend:* (a). §3.1 says company capacity "may" follow company decisions. Until M16 gives them any, the same decay stops a failing company from keeping dead capacity forever.

> **Decided 2026-11-16:** (a).

**Q135. A state changing hands.** Today a company keeps drawing its share of an occupier's sector dividends, and nothing moves its holding when the state is ceded. With Q129's accounts, the occupier's sector would also count the company's slice, so the same profit would count twice.
- (a) A holding works for its company only while the company's country controls the state. Otherwise its share counts with the controller's generic owner, and if the country no longer owns the state at all, the holding passes to the new owner's generic owner. A lost HQ moves to the capital, and a company left with no holdings is liquidated (Q141).
- (b) Holdings stay the company's wherever they end up, as foreign assets.
- (c) As (a), but occupation alone doesn't suspend a holding. Only a change of owner moves it.

*Recommend:* (a). Holdings abroad wait for branches (M17), under the foreign investment law.

> **Decided 2026-11-16:** (a).

**Q136. What founding creates (Q41).** The old founding was a national opportunity: the investment fund bought a slice of a profitable local plant at its asset value and paid itself back, so only the investment cost left the fund. M09 changed two things. The general pool no longer owns anything: what it funds belongs to the generic owner, whose dividends go to each state's upper class. And opportunities are state-industries in tiers by ROI.
- (a) **Incorporation.** The owners of a profitable generic plant form a company. Part of the plant's generic share becomes the company's holding at no charge, since its owners take the company in exchange, and its dividends still go to an upper class, now the HQ state's. The general pool subscribes the company's starting capital, which goes into its treasury for its first expansions. Until M15's shares give the pool its part, all the company's dividends go to the HQ state. This is how the design document and the notepad describe founding ("a profitable industry of decent size").
- (b) **Greenfield.** When the general pool funds a new plant (in a new state, or an industry new to the country), it's built for a new company instead of the generic owner, as with a company formed to build a mill or a line. §13.3 lists company investment among greenfield's sources.
- (c) Both.

*Recommend:* (a). Both of Strat's sources describe it, and it takes no money out of the economy: the pool's money becomes the company's capital. (b) can come later if new industries stay generic.

> **Decided 2026-11-16:** (a).

**Q137. Choosing and pacing foundings.** Under Q136 (a), proposed defaults:
- **Seed:** a state-industry in the top two tiers by its own ROI last month, with at least `global.company_found_min_size` (say 2) levels of generic size, in a state with no company of that industry (Q138). The company takes half of the plant's generic share. Railways and ports can't be seeds: M09 leaves them to the infrastructure fund, because investment can't price their pay.
- **Starting capital:** the full cost of 1 level of its industry, enough for a first expansion, × 1.2 for each company the country already has (the old progressive cost), so a country founds companies ever more rarely.

Where it's funded:
- (a) As an indivisible opportunity in the seed's tier, funded whole from the general pool like prospecting (Q121), at most one per country per month.
- (b) Only from pool money left over after every tier.
- (c) A yearly check, outside the tiers.

*Recommend:* (a), with the defaults. Founding then competes with expansions for the pool on the same ROI scale, as the old design intended.

> **Decided 2026-11-16:** (a), with the defaults, except that a state may already have a company of the industry (Q128, Q144). Q151 later replaced the starting capital with the new company's reserve, and moved the 1.2 growth per company to the seed's ROI.

**Q138. Where a company is headquartered.** Its dividends go to its HQ state's upper class.
- (a) The seed plant's state, with at most one company per industry per HQ state (§9).
- (b) The country's financial hub, the state with the most industry and the richest upper class, separate from the seed. This was Strat's choice in June 2026, so that a Lancashire mill company could be headquartered in London. It needs another limit, since §9's would allow about one company per industry per country.
- (c) One HQ per state, of any industry (§1).

*Recommend:* (a). §9's limit works as written, and a founding moves no dividends between states until the company grows elsewhere.

> **Decided 2026-11-16:** the seed plant's state, as in (a), but without §9's limit (Q128): founding discourages a second company in an industry instead (Q144). Strat first chose (b), the financial hub, then changed it the same day, thinking of modern multinationals: a company is headquartered where it was founded, and grows from there.

**Q139. Startup companies (Q41).** The notepad sets them up in one place, with fixed ids, and gives them holdings in state history (`add_to_array = { owner_companies@token:railway = 1 }` and `owner_sizes@`).
- **Where:** (a) a `companies_startup_setup` effect in `_economy_companies.txt`, run at startup before the sectors' first accounts, which also builds each company's list of holdings from state history; (b) a new definitions file, `_economy_definitions_companies.txt`, like the industries' (a new file needs Strat's say-so).
- **Test bed:** two British companies, in the `# >>> rework test industries` blocks. A textile company holds one of Lancashire's two textile mill levels (132, for example Horrockses, Miller & Co. of Preston), and a coal company holds Wales's coal (122, for example Thomas Powell's steam-coal collieries). Both sectors grow in the baseline. A railway company would be more typical, but it couldn't grow through the tiers (Q137). The 1857 roster waits for M14.
- **Names:** a startup company keeps its own name key (`global.company_name_key@`), and a founded one gets a generated name (`full_company_name`), as the MVP's localisation already does.

*Recommend:* (a), and those two.

> **Decided 2026-11-16:** (a), and those two companies, headquartered where they really were (Q146).

**Q140. When a company is insolvent.**
- (a) When its debt is above `global.company_insolvency_limit` (say 1.0) × its asset value, twice the 0.5 at which its construction pauses. Past the pause limit, debt grows only through losses, and a loss-making plant's asset value falls (never below a quarter of its build cost, `industry_asset_value_calc`), so only a company that keeps losing gets there.
- (b) After 6 months in a row with debt above the pause limit and an operating loss.
- (c) As soon as its debt passes the pause limit.

*Recommend:* (a). It's one comparison a month, and a profitable company paying off a big build can't trip it.

> **Decided 2026-11-16:** (a).

**Q141. Liquidation and the bailout (Q66).** Proposed:
- **Notice:** when a player's company becomes insolvent, an event offers a bailout or liquidation. An AI country always liquidates, until M13 gives it a policy (Q51).
- **Bailout:** the treasury pays the company's debt down to the pause limit, as a grant, since a state stake needs M15's shares. A company that's been bailed out can't be bailed out again for 5 years: the design document's rule on repeat bankruptcies, in its simplest form.
- **Liquidation:** its holdings go to the generic owner at no charge (Q40). Construction it was paying for stops, and what was spent is lost. Its debt is written off (against bank capital from M11). Anything left in its treasury goes to the general pool, and its record and id are freed.

The alternatives: a bailout that pays all the debt, and liquidated construction passing to the generic owner with the rest of its bills.

*Recommend:* as proposed.

> **Decided 2026-11-16:** as proposed.

**Q142. Company types in M10.** The MVP has private, public and state-owned tokens. Shares come with M15, and nationalisation and the "Found new SOE" button with M13. The UI plan puts a State enterprises budget line in M10: dividends on state-owned capacity (Q37).
- (a) Private and state-owned companies. A state-owned company pays its dividends to its government's treasury, on the State enterprises line, and gets no base bonus (Q130), for §4's lower efficiency. Only history and content create them: 1857 had state railways in Belgium, Prussia and Russia, and Prussia's state mines. A public company works like a private one until M15 gives it shares.
- (b) Private only. The other two wait for M13 and M15.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q143. M10's screens.** The UI plan gives M10 Macro → Companies, the company detail, owners in the state-industry detail, and Global → Companies. None of the new economy window exists yet (U0, the frame, isn't built), and M04's UI rework is on hold.
- (a) Systems only. A console report, `effect eco_company_report = yes`, beside M09's `eco_investment_report`, and the old company list in `population_economy_window` kept working with the new figures. The Companies tab comes with the UI rework.
- (b) M10 builds U0 and the Companies tab.
- (c) A temporary companies window.

*Recommend:* (a), as M09 did with its screen (Q124).

> **Decided 2026-11-16:** (a).

## Companies answers follow-ups (raised 2026-11-16, M10)

Strat's answers to Q128 and Q138 dropped §9's limit of one company per industry per HQ state, and left three details open. Strat then changed Q138 from the financial hub to the seed's state, which made Q145 moot.

**Q144. Discouraging a second company in an industry (Q128).** A country may have several companies in one industry, but founding should discourage it.
- (a) Halve the founding's ROI once for each company the country already has in that industry, before it's placed in a tier. Founding needs one of the top two tiers (above 10%), so a second company needs a seed earning over 20%, and a third one over 40%.
- (b) Double the starting capital for each company already in the industry.
- (c) A second company needs an Exceptional seed, and an industry has at most two.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q145. The financial hub (Q138).** Which state a founded company is headquartered in. *Superseded the same day: Strat changed Q138 to the seed's state, so there's no hub.*
- (a) The owned state whose upper class earns the most (`pops_earnings@token:upper_class`: wages, rent and dividends), at each founding.
- (b) June 2026's formula: total industry size plus earnings per upper-class pop, which adds unlike units.
- (c) Always the capital.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q146. The startup companies' HQs (Q139).**
- (a) Where they really were, set in history: Horrockses, Miller & Co. in Lancashire (132, Preston), Thomas Powell's collieries in Wales (122).
- (b) The financial hub, like founded companies.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

## Market headroom and surplus capital (raised 2026-11-16, after M10)

Strat, after M10's first in-game test (2026-11-16): "There might need to be another control on investment (both company and nation) such that it can approximate how much additional investment it can do until prices dip below 0%. Spending above that is restricted. Surplus treasuries that can't go anywhere should be dumped into dividends. That's usually how IRL companies work. Even private companies (should just go to their HQ state's upper class)." M10's results showed both: the urban centres and the USA's tooling workshops overbuilt on borrowed money, and company treasuries and sector capital piled up where their industry couldn't grow.

**Q147. What "below 0%" means.** A good's target price is its base price × (demand / supply)², between 0.25× and 4× (`get_price`), and the market screen shows each price as a percentage above or below base.
- (a) The price falling below base: supply passing demand, trade included.
- (b) The new capacity's margin falling below 0.
- (c) The target price falling below the actual price.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q148. Whose headroom limits whom.**
- (a) Market-wide and shared: the market's demand less its supply, less the output of construction under way anywhere in the market. Each country's funding uses it up, in rank order. It limits expansions and new plants by sectors, the general pool and companies. Upgrades and prospecting are exempt.
- (b) Per country: its own production against its own demand.
- (c) Market-wide, split between members by GDP.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q149. When a company's treasury is surplus.** Surplus is paid out as dividends: to the HQ state's upper class, or to the government for a state-owned company, whatever the company's type.
- (a) Above a reserve: what its construction under way still has to pay, plus 10% of its asset value. Each month, after the month's funding, anything above that is paid out.
- (b) The same reserve, with 10% of the excess paid out each month.
- (c) Money not invested within 12 months.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Q150. Beyond companies.**
- (a) Sector capital too: the generic owner's capital above the same reserve goes out as the sector's dividends, by size.
- (b) Companies only.
- (c) Sectors, and the general pool's surplus back to the classes that invested it.

*Recommend:* (a).

> **Decided 2026-11-16:** (a).

**Defaults taken without a question** (raise any of them to change it):
- A level's output is its newest PM's base output at full production, before modifiers (`pm_output_amount` × `building_production_multiplier` × base employees). Construction under way counts at that rate.
- A sector that makes several goods gets the value-weighted mean of its goods' headroom, in levels, weighted by each good's amount at base price.
- The headroom is worked out once a month, after prices move, on the market leader (`investment_headroom@<good>`), and each country turns it into levels for its sectors (`sector_headroom@<sector>`) when it funds.
- Railways and ports aren't limited: the infrastructure fund builds them where states are short of transport (Q122).
- The reserve share is `global.capital_reserve_share` (0.1). A sector's asset value is its plants, built and being built, at its newest methods, as for its debt limit (Q118).
- The reserve counts the bills still to come: each project's monthly bill × its months left, and the full cost of what was started this month. A company or sector in debt pays nothing out.
- A founding also needs a level of headroom in the seed's sector.

**Q151. Founded companies' idle capital.** With Q149, a founded company that can't grow pays its starting capital out. Britain's new iron and coal companies hold mines whose deposits are all worked, so the general pool's capital (a level's full cost × 1.2 per company the country has, Q137) sat unused and then went to their HQ states' upper classes all at once: payouts of £1.2–1.7M in a month.
- (a) Only a plant with an expansion or a prospect of its own that month can seed a company.
- (b) Keep it: capital a company can't use goes to its HQ's upper class.
- (c) Keep any profitable seed, but start the company with only its reserve (10% of the value of the holding it takes), so there's little to pay out.

*Recommend:* (a).

> **Decided 2026-11-16:** (c), not as recommended. This replaces Q137's starting capital. Default taken: the 1.2 growth per company the country has moves from the starting capital to the seed's ROI, which is divided by `global.company_found_growth` (1.2) for each company the country has, beside Q144's halving per company in the industry, so founding still slows as companies multiply.


## M12 implementation decisions (2026-11-17)

Strat approved the complete M12 implementation plan after resolving these follow-ups:

- **Starting equilibrium:** P = 1 is the calibrated starting condition, not an automatic accommodation target. Lending, defaults, GDP and issuance may subsequently cause inflation or deflation.
- **Q52/Q67 cash coverage:** inflation revalues all stored cash and financial claims, including company treasuries, sector retained capital, investment funds and construction cash reserves. Pending monetary settlements must remain consistent; physical assets and historical statistics do not scale.
- **Q47 revised:** mined valuables automatically add physical currency reserves, without government purchases or treasury spending. They remain ordinary goods too, including mine revenue, consumption and trade. The reserve addition is an explicit abstraction; remove the old fixed price and trade exclusion.
- **Q46 exception:** retain M11's nominal `base_money` issuance counter and nominal minting input. Divide by P at every real-money boundary. All ordinary money values remain real.
- **Provisional coefficients:** the agent may select conservative implementation values, with historical tuning left to M14. The approved numerical table and formulas are recorded in the M12 milestone. The absent-law fallback is no standard; the pegged token supplies coefficients without a bilateral peg controller.
- **Validation:** use a fresh M12 baseline and controlled simulator interventions. In-game completion requires new startup and two-month saves, and must remain explicitly pending if those are unavailable.


## M13 clarification from Strat (2026-11-17; implemented 2026-11-18)

Income taxes need independent free-class rates, a per-head component and marginal income slices, with a disabling modifier. Asset taxation distinguishes land use, property/wealth, peasant yield and owned capital. Corporate taxes apply to sector/company profits. Sales taxes and tariffs are selected per good with nationally cached bases. Tax-level laws multiply taxes by .25/.5/1/2/3 independently of the five adjustment buttons. Higher adjustments carry convex ongoing PP costs, weighted more heavily for taxes. Spending laws provide separate lower/upper cost and benefit modifiers; buttons interpolate between them. Universal Healthcare's example is £100–£180 per thousand people and +30%–+120% growth. Operations' daily combat sampling and maintenance stockpile decay are explicitly deferred. Bureaucracy recruits staff; patronage gives PP; public works speeds construction. The M13 milestone distinguishes these decisions from provisional implementation coefficients and ownership proxies.


## Economy audit follow-ups (Strat, 2026-12-21)

- **Market leader's resources:** the leader gets a duplicate of all the military resources its market makes, on top of its own, like Victoria II. If a market makes 500 steel, the leader gets another 500. This is intended, not a bug.
- **AI budgets** should loosen again when finances recover. A simple version is in (`ai_budget`). The budget and economy AI needs a full revisit later (backlog).
- **Railways and ports** should be built by investors, not always the government. They're now ordinary investment opportunities whose ROI also counts what the state's industries gain from the relieved shortage. The infrastructure fund builds what investors leave. Default taken: that gain counts in full (`global.investment_transport_benefit = 1`).
- **Maintenance:** `reliability_factor` isn't a country modifier in HOI4, so the maintenance line's reliability effect now goes to attrition and air accidents instead. Default taken; the size wasn't discussed.


## Macro → General (Strat, 2026-12-21)

- **Layout:** three boxes, few words, icons first. Hide classes the country doesn't have, and give each class its own icon. The Factories category shows as "Manufacturing". GDP shows its world rank, and clicking a class opens a population side panel. Slaves only get a tooltip.
- **Tooltips** should look like HOI4's own, as in the industry tooltips and the old budget menu.
- **Investor confidence** should set how much investors put in compared to the money coming into the Investment Fund and the companies' own investment. Above 100 they borrow. Below 100 they pay debt down and save, and eventually invest less, so money piles up. Built 2026-12-21 (`investment_confidence_calc`). Defaults taken, all `global.investment_confidence_*` in `_economy_setup.txt`: full borrowing from 120; most cautious at 50, where 90% of the money is held back, the reserve is 30% of plant value and all of the pool's income repays its debt. Sectors and companies follow it too: at 100 or below they start only what they can pay for in full.


## Macro → Finance (Strat, 2026-12-22)

- **Class order:** upper class on top, then middle and so on down, everywhere classes are listed.
- **Minting** is five fixed levels, 0/1/3/5/10% a year. The income stays with the market leader. Yearly inflation beyond 4% costs stability.
- **Panic button:** one button to print and devalue, which also covers suspending gold payments. What it does may differ by monetary law. Defaults taken: a tenth of the coins, once a year, 12 months without gold (`global.currency_print_*`, `global.currency_suspension_months`).
- **Independent central bank:** sets its own rate, up with inflation and down when prices fall. It alone gives emergency loans. The government can still bail banks out, from the treasury.
- **Bank status:** five steps, from Sound to Insolvent.
- **Buying gold:** yes.
- **Lending rate and base rate:** the bank-and-coins icon is the central bank's base rate. The lending rate uses the percent icon.
- **AI minting** waits for the AI revisit.

## Macro → Companies (Strat, 2026-12-22)

1. **Build now:** Nationalize, Privatize, Found State Company, Bail Out and Close Down. Buying shares waits for M15.
2. **Nationalizing** costs what the company is worth, less its debt, times a multiplier from the property laws: strong ones make it dearer. Defaults taken (`nationalization_cost_factor` in `_internal_politics_tokens.txt`): arbitrary −50%, customary −25%, state ownership −50%, cooperative ownership −25%, property rights +25%, intellectual property +50%. Two more defaults: the company's savings count in the price, and a law that makes nationalizing cheaper makes selling cheaper too, so buying and selling back never makes money.
3. **Founding a state company:** both ways, a new plant or buying out part of an existing one. Default taken: it buys half of what the plant's local owners hold (`global.company_buyout_share`).
4. **Grants to all companies** are dropped. Single companies keep theirs. Defaults taken (`global.company_grant_rates`): 0, 0.1, 0.2, 0.4 or 0.8% of its assets a month.
5. **Bankruptcy** can be handled from the panel as well as from the event.
6. **The list** shows only your companies and the foreign ones in your market. **The stock market is per market**, not per country (M15). How branches inside one market should work with that is still open (M17).
7. **Company icon:** its industry's icon with a small type badge. Real logos only for famous companies, later.
8. **Names** should fit the era, but having enough of them that they don't repeat matters more. Built: a first word (its state's name, a family name, another word, or from 1950 a modern brand) that no company has had yet while one is left, plus a form that suits it and the period.
9. **Market share** is of your own market. Global share goes on the Global tab.

- **Controls for every company at once** (Strat asked for a few, open as to which): a bankruptcy policy and Privatize All.
- **Behavior icons:** Strat prefers the reused mod icons from the mockup to the generated set. Reusing icons is fine.

## M15 and M16: shares and strategy (Strat, 2026-12-22)

1. **Two values:** what a company is worth on paper (its plants) stays separate from what its shares are worth. Banks look at the plants, so borrowing limits and bankruptcy still use `company_asset_value@`.
2. **Banks** get dividends on the shares they hold.
3. **Reorganizing** instead of closing is only possible under Debt Restructuring (`law_debt_restructuring`). That's the point of the law.
4. **Monopolies:** laws set how much of a market a company can buy its way to. Defaults taken (`company_market_share_limit`): 50% without a law, 25% under Anti-Trust Regulation, no limit under Industry Titans and Royal Monopolies. A company can still grow past the limit by building. Big companies also grow complacent.
5. **Research** leads to breakthroughs: a bar that fills up, then a one-time research bonus for the country in the company's line of work. Default taken: 25%, one use.
6. **A crash** hits banks and investors: share prices fall, banking confidence drops, and investor confidence is down for a year. The bigger the bubble, the worse.
7. **Behavior:** the player picks one for the companies their government owns, or leaves it to them. Private and public ones decide for themselves.

Other defaults taken:

- **Buying shares:** a tenth of the company at a time, only of public companies of your own country, and only while your laws let the government invest. Owning most of a company doesn't make it state-owned. Only nationalizing does.
- **Bailouts** give the government new shares for its money, up to 80% of the company.
- **State-owned companies** can't reorganize.
- **Company research** is paid out as middle-class income.
- **Going public:** after 36 months, worth £1M or more, with a trailing margin of 8% or more.
- **Small exchanges** crash quietly: a crash hits the economy in full once the exchange is worth 5% of its market's yearly GDP.
- **Mergers:** only between companies of one country, 24 months apart for each buyer.
- **Know-how:** a company's research improves only its own plants. National know-how stays in the backlog.
- **No Reorganize button** on the side panel: it's a choice in the bankruptcy event, and a bankruptcy policy.
- **The AI** reorganizes bankrupt companies when its law allows it. It doesn't buy or sell shares, or give orders.

## M17: branches and influence (Strat, 2026-12-23)

1. **Dividends** are split, mostly by how much the company gets to send home. A branch's profit is taxed where it's earned. The personal income tax on dividends is paid where they're sent.
2. **The stock market** lists only the company, not its branches. A branch cut off from its parent, by nationalization or an event, becomes an independent company, and can be listed then.
3. **In the host's sectors** a branch is a company slice.
4. **Lobbying:** the full economy side now. Companies spend on it, gain influence, fund an interest group and back a law. The politics rework decides what that does.
5. **Monopolies:** nobody else can build in the industry, its goods cost more, and the company pays the treasury a fee.
6. **No foreign investment law** works like Regulated Foreign Investment.

Defaults taken:

| Law | Of an industry foreigners can hold | Of a branch's dividends that can go home |
|---|---|---|
| Foreign Investment Banned | 0% | 25% |
| Capital Controls | 15% | 20% |
| Regulated, or none | 25% | 60% |
| FDI Encouraged | 50% | 90% |
| Foreign Concessions | no limit | 100% |

- **An industry counts as at least 8 levels** for that limit, so foreigners can open one where there's none.
- **Going abroad:** a company needs to be two years old and make 5% or more. It opens one branch per country, at most one a year and eight in all. Local investors choose first.
- **Nationalizing a branch** pays its parent and makes it state-owned. It can be listed once it's privatized. A branch that's cut off or sold is listed at once.
- **Opinion:** −30 from the parent's country, fading by 1 a month.
- **War:** nothing goes home, and a branch nationalized in wartime isn't paid for.
- **Monopolies:** up to 25% dearer goods, a fee of 5% of revenue, and complacency grows faster. A company needs 35 influence to ask for one, and asks at most every five years.
- **Lobbying** costs 0–4% of profit, by behavior. State-owned companies don't lobby.

## M18: development programs (Strat, 2026-12-23)

1. **Unspent money** stays in the program's own pool and is refunded when the program ends or is cancelled. It never becomes sector capital, which would have paid it out as dividends (Q150).
2. **Market headroom** (Q147) applies, but a program may build past it depending on its goal, for example jobs.
3. **The goal** also sets the order a program funds opportunities in.
4. **Opportunities:** expansions and new plants, PM/AM upgrades, and prospecting.
5. **Who owns what's built** is the player's choice.
6. **The cap** on all programs together stays `global.government_investment_max`.
7. **The window** follows Geoplanetical's "Prepare an investment": sector, recipient, goal and budget, then whether the plan makes sense, its risks, what will likely be built, jobs, and buttons for recommended changes. It says so directly, in Redux's own style, without an adviser character.
8. **Recipients:** private investors, the state (its own company in the sector, founded if there's none) or one company, as a free grant.
9. **Building past headroom:** Jobs ignores it, Cut Imports may build as much as the country imports, Growth obeys it. Jobs skips upgrades that cut jobs.
10. **Whole Economy** programs pay straight into the Investment Fund, so there's nothing to refund.
11. **The AI** doesn't start programs until its revisit. It keeps its automatic payment into the Investment Fund.
12. **Every list in the program windows scrolls.**

## States tab (Strat, 2026-12-23)

1. **It replaces the state economy window** and its popups. The map's state button opens it at that state. Foreign states are shown without controls.
2. **The old window** is deleted once the tab works in-game.
3. **The windows are country context**, with the open state in a variable, like Debt and Taxes. Nothing is refreshed monthly for each state.
4. **Downsizing** is only for what the government's companies own.
5. **Buy Out** takes half of what local owners have, into a state company.
6. **All / Core / Colonies** filter the list. The debug buttons sit at the bottom of the state panel. The class pie chart is gone.
7. **State category upgrades** get a small section on Overview. How they work was decided on 2026-12-25, below.

## States tab changes and state category upgrades (Strat, 2026-12-25)

1. **Category upgrades** are a project the government pays for monthly, about two years long and pricier for each category. The state needs enough people, most of its slots used, and transport with room to spare. The AI can follow the same rules later.
2. **The population it needs is low**, because a category is about density. Strat has an older list in some notes, which isn't in the repo, so the numbers in `state_category_setup` are defaults: about nine in ten of the states that start in a category have more.
3. **Another country's states** can be listed: right-click the economy button on the map. A click opens the state and its country's list. The top left shows the flag, the name and how many states, with a button to go back.
4. **Words:** Population, not People. Unemployed, not Jobless or No Job.
5. **The list** has no GDP per head: too crowded. Deposits show their quality. Education is shown next to literacy and schooling.
6. **The economy window** gets a close button, and narrower tabs to make room for Global.
7. **The old state window is deleted**, with its construction and method popups and their monthly work.
8. **The old tooltips come back** in the States tab, above all the industry and production method ones: they're more specific than the new tab's first ones. They had half stopped working since national sectors (M04), so they're fixed too.
9. **HOI4's state buildings** are built from Overview: infrastructure in Transport, and air bases, anti-air and radar below the state category. Only the player and the AI can build them. They cost roughly what contracting civilian factories to build them would. The size, 10 factories, is a default.
10. **Infrastructure mostly raises the cap** on transport from population (Q103), and lets each person carry a little more. The numbers are defaults that keep the old 40 and 0.0055 at the 1857 average of 3.3 levels: a cap of 10 plus 9 a level, and 0.0038 plus 0.0005 a level for each thousand people.
11. **The Global tab** gets a mockup first and isn't built until Strat has reviewed it. It uses figures that are really global, not what a country can trade with, worked out at most once a month for the whole world (`ui_planning.md` §7.0). After the first version: Global instead of World, trade next to the goods with pie charts by market, subsistence counted in farming, and no World Confidence.
12. **Icons:** the same thing always gets the same icon. Inflation uses the player's currency icon and rates the percent icon.
13. **`global.gdp`** is fixed: it's in the base currency.

## Global tab (Strat, 2026-12-26)

1. **The second mockup is approved** and built (`ui_planning.md` §7.0).
2. **Trade stays as it is.** Exports above production are fine. Exports and imports that don't match are strange, and Strat will revisit trade separately.

## Ownership, Tribal pops, education and the Budget tab (Strat, 2026-12-28)

**Q152. Recessions.** A crash while the country is already in a Recession becomes a **Depression**.

**Q153. The economy follows ownership.** Whoever owns a state runs its economy: its pops, industries, taxes, jobs, statistics and lists. Who controls it matters only for what an occupation cuts off (Q155), and for HOI4's own military figures.

**Q154. Tribal pops.** A sixth class, first in `global.pops_array`: people "in stasis". They earn nothing, buy nothing, pay nothing, aren't hired, drafted, enslaved, administered or schooled, and only become peasants. Peasants are the only class that can become Tribal. They grow with the population.
- **The start:** `tribal_share` in the state history, from 1857 estimates by Claude, one per state, for Strat to review (`redux-eco-sim/tools/tribal_share_1857.csv`; `tools/make_tribal_history.py` writes them into the files). Raised on 2026-12-29 after Strat's review, from 68M to 108M people in 835 states: too many Tribal pops, and too much settling, is better than too few.
- **The icon** is the Bedouin variant everywhere (Strat, 2026-12-29). The Berber, Mongolian and Tibetan ones are in the game as `GFX_eco_class_tribal_<variant>`, unused.
- **Tribal countries** will join the economy later (done 2026-12-30, see the end of this file). AFR and UCT never will: AFR is an optional tag that merges countries to save time, and UCT can't be played.

**Q155. Occupied states, and settling.**
- **An occupied state stays in its owner's economy, cut off:** it works at about half its output, pays no taxes, sends no soldiers, has no bureaucrats and builds nothing. Its projects wait, without bills. The occupier gets nothing for now.
- **Tribal to Peasant** takes decades. It needs free farmland, and goes faster with the government's reach (administrative capacity, infrastructure, railways), technology (`tribal_settlement_factor`) and literate peasants. Colonization laws have no part in it.
- **Peasant to Tribal** happens only where the land is overcrowded and the government barely reaches. Slow and rare.

**Q156. Education by class.** Peasants and the working, middle and upper classes each have their own literacy, schooling and higher education. Slaves and Tribal pops have none. A state's or country's figure is the average over everyone.

**Q157. Access.** Laws and technologies give everyone some access, plus some for each wealth level. A class moves toward what it has access to by 0.1 points a month plus 2% of the gap, up or down. The Education budget line scales access.

**Q158. Qualifications** are kept by class and move with people. Only a class's qualified people can move up.

**Q159. What education does,** besides qualifications: a little research speed, a little output (most in industries with many middle-class jobs), and faster settling of Tribal pops.

**Q160. Industrial Subsidies** in the budget get a list of sectors to tick, like the Sales Tax's goods. It's the same setting as the ticks on Macro → Sectors, which stay.

**Q161. The M13 test panel is deleted.** The Budget tab has its controls now.

**Q162. Tariffs** can't be set for now. They move to the trade tab, so their code stays.

**Britain's schools (Strat, 2026-12-29).** Britain keeps Religious Schools, since state schools came in 1870, but the state had paid grants since 1833, so it starts at Very High education spending. Religious Schools gave too little for that to hold its 60% literacy, so its access went from 8% to 25% for literacy and from 0 to 15% for schooling.

**Defaults of mine, to tune:** settling 0.06% a month before bonuses, up to 4 times that with full reach (`global.tribal_*`); the education laws' access values; `global.education_research_*` (5% research speed at full literacy, 0.5% for each point of higher education); `global.literacy_output` (2%, plus 40% of the middle class's share of an industry's jobs, at full literacy); four technologies' settling bonuses (Steel Plow, Barbed Wire, Dry Farming, Tropical Medicine). The literacy bonuses of technologies are Strat's own.

## Housing, land and forests (Strat, 2026-12-29)

These replace the plan sketched in commit `340d67af7`, which never ran and was removed in M05.

**Q163. What housing does.** Homes limit how fast cities grow and set the cost of living there, and they're something to invest in. The working, middle and upper classes need homes. Peasants house themselves, slave owners house slaves, and Tribal pops need nothing.

**Q164. One stock of homes per state,** with density. As land gets dear, new homes are built denser, which costs more and uses more steel. Technology makes density cheaper.

**Q165. The investment fund builds homes** when rent returns enough, from the same savings as factories and railways. The government adds its own under the Housing laws. No mortgages and no real estate companies for now.

**Q166. Rent.** The working class rents. The middle class owns part of its homes, more as it gets richer. The upper class owns its own and collects private rent. The state collects rent on public homes. Rent counts in GDP.

**Q167. Too few homes** raise rent, slow the growth of cities without ever stopping it, spread disease (healthcare and technologies such as Sewage System reduce it), and lower stability a little. They don't lower output.

**Q168. City land.** Homes, factories and mines all take a little of the state's arable land.

**Q169. Forests are back.** They take land, limit logging in place of wood deposits, and become farmland when cleared. Starting forest is drafted from the map's forest and jungle terrain. Wood needs rebalancing.

**Q170. Forest policy** (cut down, keep, regrow) is automatic: dear wood and scarce farmland lead people to clear, and Environmental Protection laws limit it. The player can set it for any state. The AI uses the default.

**Q171. Land has a price in each state,** from how crowded and how rich it is. Homes and new farms pay it to the land's owner, and the land tax uses it.

**Q172. Who owns farmland is set by law,** for the whole country: Property Law sets the share of peasant output paid as rent, in place of the flat 20%.

**Q173. A new Housing line** in the budget, with the usual five levels. The Housing law decides what the money does. Grayed out under No Public Housing.

**Q174. Orders in one state:** Build Homes and Sell State Land. No slum clearance or land reform orders.

**Q175. State land is the farmland nobody works.** The government sells it a piece at a time for income, and sold land settles faster.

**Q176. Britain keeps Free Market Capitalism** at the start, which forbids subsidies, development programs and government investment.

**Defaults of mine, to tune** (in `pops_global_var_setup`, `_economy_setup.txt`: `global.homes_*`, `global.land_*`, `global.forest_*`):

- Homes: 13% of a worker's income in rent at the start, a 7% usual return, 1% of a state's homes a month at most, 0.1% wear out a month, 300 thousand people per unit of farmland (500 km²) at the lowest density and up to 8 times that. A 1% shortage raises rent by 3%.
- Middle class: owns nothing at wealth 15 and 2% more for each level above it, up to 80%.
- Overcrowding: harmless up to 5%. Past it, each 1% slows peasants moving in by 4% and costs 0.25% stability (up to 5%), and 0.3% of the people without room die each month before laws, technologies and healthcare.
- Peasants' rent by law: Arbitrary Enforcement 30%, Customary Tenure 15%, State Ownership and Leasing 20% (three quarters of it to the state), Cooperative Ownership 5%, Property Rights and Intellectual Property 20%.
- Housing budget: 0.006 a month for each thousand people governed at the highest level (`housing_cost_per_k`), about £0.07 a person a year. Housing Assistance pays 20% more of workers' rent at each level, up to 80%.
- Forest: 6 units (3,000 km²) per level of logging, 0.25% cleared a month, regrowing on 0.5% of idle land a month. The starting forest is 44M km² in 1,131 states (`redux-eco-sim/tools/forest_land_1857.csv`), drafted from the map's terrain.
- Law and technology values: Housing, Land Development and Environmental Protection laws, and ten city technologies.

**Found while testing, for M14:** the land tax is now charged on land's value and the property tax on homes' value, which raises asset taxes a lot in farming countries (Russia, India, China), so their rates need balancing.

**Screens (approved 2026-12-29).** The States panel gets a Land tab with homes, farmland and forest, and Overview loses its farmland. The list gets a fourth problem, homes. The budget gets a Housing line, grayed out under No Public Housing. Mockup: `Documents/EoaNBR icon drafts/housing_mockup.png`.

## Population change, migration and assimilation (Strat, 2026-12-29)

Population change, homelands and assimilation (2026-12-29) and migration within a country and abroad, with its laws (2026-12-30), are built. Strat reviewed the first architecture; the second version is below.

**Q177. Population change gets its own system,** with birth rates and deaths of children, by disease and by famine. HOI4's population modifiers don't work for single states. It's built together with migration.

**Q178. HOI4's own changes still count.** Events and focuses change a state's population with HOI4's effects, so whatever HOI4 adds or takes keeps flowing into the classes (`pops_population_growth`).

**Q179. People move between a country's own states and between countries.** It has to be cheap: each operation costs far more in HOI4 than in other games, and nothing guarantees that data is cached.

**Q180. What moves them:** wages, jobs, free farmland and homes pull, and war, unrest and discrimination push.

**Q181. Who moves is mostly who can afford to.** The middle class moves the most and the working class some. Peasants rarely move unless they're desperate, as in Ireland. China and India must not flood the world as in Victoria 2.

**Q182. Cultures and religions move with people,** and minorities matter. They assimilate where they arrive, but only Tolerated cultures do: Marginalized and Promoted ones don't (agreed with Van).

**Q183. Leavers could go into one global pool** that is then shared out. Strat wants to discuss the architecture before it's built.

**Q184. Aim for the historical scale:** Ireland loses about 200,000 people a year, and the USA gains about as many.

**Q185. Migration laws** set how many may enter or leave and which cultures. Contract Labor brings workers to plantations and mines.

**Q186. One paid order,** Encourage Settlement in a state. The rest is laws.

**Q187. Unrest from migration** waits for the politics rework. Until then, only figures show it.

**Q188. Refugees** leave occupied states, a few each month.

**The slave trade** comes later, in a pass of its own over slavery (Q192).

### Architecture, second version (2026-12-29)

Strat reviewed the first version and replaced its random shortlists with push, pull and two sweeps. All of it is in the mod. The costs come from a working prototype in a copy of the mod in the simulator (`redux-eco-sim/runs/migration_prototype/`): 1,131 populated states, 166 countries, 5,902 state cultures.

**The rule: cost follows the number of states, never states × states or states × cultures.**

**Push and pull.** Each state has both.

- **Pull** is room (open jobs, free farmland, homes) × how good its wages are × modifiers. It decides what share of arriving people a state gets.
- **Push** is 1 in ordinary life. Crowded land, unemployment, hardship, famine and occupation raise it, × modifiers. It decides how many leave, together with what each class can pay.
- Four new modifiers, usable by laws, ideas, technologies and events: `migration_pull_factor` and `migration_push_factor` for a country, `local_migration_pull_factor` and `local_migration_push_factor` for a state.

**A country's turn,** once every three months, a third of the countries each month:

1. **First sweep over its states.** Each works out its push and pull, and its leavers go into the country's pool, by culture, in exact proportion. Nothing is random.
2. **Abroad.** Part of the pool goes to the world's pool, more of it the better the rest of the world looks. The country then takes its share of the world's pool by its own pull, up to its law's limit.
3. **Second sweep over its states.** Everyone in the pool is shared out by pull, so a state with twice the pull gets twice the people. A state first takes cultures it already has, homelands more than others, then whichever culture is next in the pool. That keeps each state to a few cultures a turn.

Anyone nobody has room for waits in the pool until the next turn. Births and deaths run every month, and assimilation once a year for each state.

**Results:**

| | First version | Two sweeps |
|---|---|---|
| Share of the monthly tick | 0.8% | 1.9% (1.3% with turns of six months, 3.9% every month) |
| The same with ten times the migration | 2.2% | 4.1% |
| The USA's three biggest gainers take | 98% of arrivals | 22% |
| States that gain people in the USA | 7 of 55 | 39 of 55 |

- Over 24 months, every person is accounted for to within 200 of 1.257 billion, with no negative classes and every state's culture shares adding up to 1. State culture entries fell from 5,902 to about 5,700.
- Britain loses the most (Irish hardship) and the USA gains the most, before any tuning.
- **It's paid for.** `market_setup` no longer searches the whole world on every market update (`market_members_update`), which took 2.7% off the tick with identical results over 60 months.
- **Still to do when it's built:** the world's pool has to carry people's schooling. A country's pull abroad has to compare its wages with the world's, because size alone makes Qing China and the Raj attractive.

**Population change (built 2026-12-29)**

- `POPULATION_YEARLY_GROWTH_BASE` is 0 instead of 0.010, which turns off HOI4's own growth and nothing else. Events and focuses that change population still work, through `pops_population_growth`.
- `monthly_population` (laws, technologies, ideas, focuses) changes births: +100% is worth 10 births per thousand people a year, what it was worth before.
- **Rates,** per thousand people a year (`population_monthly`; the numbers are in `pops_global_var_setup` and are Claude's defaults):
  - Births: 46, less 0.16 for each 1% of literacy and 18 at an average wealth of 100.
  - Children who die young: 43% in a poor, illiterate state. Disease: 9. Both fall by 0.6% for each 1% of literacy, by up to 80% with wealth, and with healthcare and medicine. They rise by 7% for each level that peasants' wealth is below 8.
  - Everything else: 10.
- **Healthcare and medicine save lives** instead of raising growth. The Healthcare budget no longer feeds `monthly_population`, and 20 medical and sanitation technologies have `disease_deaths_factor` instead of it. A state can have its own `local_birth_rate_factor` and `local_disease_deaths_factor`, which HOI4's population modifiers couldn't do.
- **Famine** (`famine`, 0 to 1) starts by itself where peasants' wealth is under 4, or from `start_famine`. The worst kills 1% of peasants and workers a month, and nobody else. It eases by 0.05 a month once its cause is gone.
- **Overcrowding** still kills only city people (`homes_deaths`).
- **Countries the economy leaves out** (109M people, among them Siam, Vietnam, Burma and Morocco) grow once a year at a flat 5 per thousand plus their `monthly_population`.
- Each state keeps last month's figures for the screens: `pop_births`, `pop_deaths_child`, `pop_deaths_disease`, `pop_deaths_old`, `pop_deaths_famine`.
- **Results over five years** (simulator): the world grows by 0.64% a year, Britain and France 1.1% and 1.0%, the USA 0.8% before immigration, Qing China 0.6% and Russia 0.5%. It costs 0.2% of the tick.
- **In-game check (Strat's September 1857 save):** the world grew by 0.225% in four months in both the game and the simulator, and Britain by 0.36%. Five states where the game had events that move people differ by whole thousands, and their classes followed. Peasants in Russia and China are 1 to 3 wealth levels richer in-game, so they lose fewer children there. No math errors and no famines.

**Who moves**

- Middle class most, working class some, upper class and slaves never. Each class's rate depends on whether its wealth can pay for the trip.
- Peasants leave only when push is high, and only as far as they can pay. In the simulator their wealth is 11 in Ireland, 8 in Guangdong and 7 in Bengal, so few leave Qing China or the Raj.
- Crowded land alone can't pick out Ireland: two thirds of the world live where over 20% of peasants are more than the land can feed. So a state has a `hardship` value, high in Ireland from the start, raised by famine and events, and fading over the years.
- The second brake is the host: its law's limit, and never more than it has room for.
- Occupied states have a high push and no pull.

**Homelands and assimilation**

- Homelands are a list Strat edits by hand: `redux-eco-sim/tools/homelands_1857.csv`, one row per state. `make_homelands_list.py` drafted it: a state is a homeland of every culture that has at least 25% of its people in 1857, and each culture's biggest state is one even below that (not for resilient cultures). That gives 2,131 homelands in 1,450 states. History or events can add or remove any (`homeland@<culture>`).
- In its homeland a culture never assimilates, leaves less, and draws its own people back more.
- Elsewhere a Tolerated culture joins the largest Primary or Promoted culture of the state, as fast as it meets it: rate × that culture's share. The rate is 2% a year, 3.5% within the same family and 6% within the same group (`global.family@`, `global.group@`, which the mod already has).
- Resilient cultures (the Jewish group, Romani and Domari) assimilate at a tenth of that and are only trimmed under 100 people.
- Religions can be resilient too: the Druze have no culture of their own in the data, only a religion in three states. A resilient religion is never trimmed, and when a culture assimilates or is trimmed, its religion's followers stay.
- **Trimming,** once a year: a culture under 100 people, or under 1% of a state, joins the state's largest accepted one. Homelands and resilient cultures are safe. So is a group that got newcomers this year. Otherwise no immigrant group could ever grow past 1%, because a country's arrivals are split over many states and cultures.
- **Religion follows culture.** Each culture has a main religion, worked out from the 1857 data (Irish Catholic, English Anglican, Ashkenazi Jewish), and takes it along. 126 of 666 are unclear and need a look by hand. Religions don't convert.

**Homelands and assimilation as built (2026-12-29)**

- Strat: start from the draft list as it is. `make_homelands_list.py --write` checks the CSV and puts it in the mod (`homelands_setup` in `_global_constants.txt`), for the 1857 and 1870 starts alike.
- `assimilation_yearly` takes a twelfth of the states each month, and adds 0.27% to the tick. Countries outside the economy have their turn once a year.
- **Tiny groups:** Marginalized ones are trimmed too. A group under 100 people goes even if it's resilient or got newcomers. Where nobody is Primary or Promoted, tiny groups join the largest culture.
- **Left for migration:** the main religion of each culture. For now, when a culture assimilates, its religion's followers stay as they are.
- **Fixed on the way:** sorting a state's cultures or religions could list one twice, and the demographics screens never recognised Marginalized cultures and religions, because they read a list that doesn't exist.
- **Results without migration:** 1.1M of 1,257M people change culture in the first year, mostly trimming, 9.2M in 10 years and 28M in 50. No culture disappears. In the USA, Yankees go from 27.5% to 32.0% in 50 years and Irish from 5.0% to 1.4%. In Russia, Russians go from 32.2% to 34.9%. The Prussian Poles go from 7.9% to 7.2% of Prussia, and the English stay at 30.4% of Britain's empire. The largest losers in 50 years are the Bhili (57% left), the Hokuriku Japanese (66%) and the Irish (81%).

**What changes assimilation's speed (Strat, 2026-12-30)**

- Strat: ideas like the USA's Promotion of Assimilation, Cultural Exclusion and Quota Migration speed it up. Multiculturalism and the laws that welcome immigrants slow it down.
- The sizes are Claude's defaults: Cultural Exclusion +25%, Quota Migration +20%, No Migration Controls -10%, Encouraged Immigration -20%, No Borders -30%, Multiculturalism -50%. Ideas: Promotion of Assimilation and Dixie Assimilation (USA) +25%, France's Assimilation Colonial Model +25%, Saxony's Forced Sorbian Assimilation +50%.
- In 1857 that makes Prussia and France +25%, Britain +15%, the USA -10% and the Ottomans -20%.

**Migration within a country as built (2026-12-30)**

- `migration_monthly` runs near the start of a country's month, so the rest of the month already counts the people who moved. Each country gets the turn with the fewest states so far, so the three months have about as much to do (474, 492 and 489 states in 1857).
- **Different from the prototype:**
  - The state with the strongest pull goes last and takes everyone left, so the pool is empty after each turn and nobody waits in it.
  - The second sweep has two rounds: people of cultures a state already has, then everyone else. In one round, the first states took all the Irish and London got none.
  - A group of 100 or more keeps its culture in a new state and isn't trimmed that year. The prototype needed 0.2% of the state, and a third or more of Irish movers were counted as something else.
  - Culture shares are rounded, not cut off, which would have shrunk every minority a little each turn.
  - Slaves and Tribal pops stay, so their part of the cultures they belong to can't leave.
  - Movers become peasants or workers by whether their new state has land or jobs.
- **Religion:** `culture_religions_1857.csv` gives each of 671 cultures one religion, for Strat to edit. It comes from the 1857 data, with Claude's choice where those are split. 158 are marked unsure. Romani and Domari take the religion of wherever they live. The mod's religions are an odd fit for some states, such as Nepal, which is Gelugpa.
- **Hardship** starts at 1 in Leinster, Connaught and Munster and 0.7 in Northern Ireland. It fades by 0.04 a year.
- **Rates** (Claude's defaults, in `pops_global_var_setup`): a year, 1.8% of the middle class and 1% of the working class that can pay for the trip, and 0.84% of peasants for each point of push above 2.
- **Results:** in the first two years Britain moves 113,000 people a year, mostly Irish to London, Lancashire and the Midlands, and the USA 49,000, from New York, Massachusetts, Pennsylvania and Ohio to Kansas, Minnesota, California's Central Valley and Texas. Elsewhere few move: on the stripped map there are hardly any workers and few people can pay for the trip. That's for M14.
- Over 20 years nobody is lost, no culture's share goes wrong and religions stay within 0.2%. Small scattered cultures shrink a little faster than without migration, such as the Luxembourgish (-9%), because small groups far from home get trimmed.
- **Cost:** 1.3% of the tick, plus 0.35% for the workers and middle class it brings to states that had none.

**Laws** (people in per year, as a share of the country's own):

| Law | In | Out | Who |
|---|---|---|---|
| No Borders | 3% | free | anyone |
| Encouraged Immigration | 2.5%, and poorer people can afford the trip | free | anyone but Marginalized |
| No Migration Controls (default) | 1.5% | free | anyone |
| Regulated Migration | 0.75% | free | anyone but Marginalized |
| Quota Migration | 0.3% | free | Primary and Promoted, few Tolerated |
| Contract Labor | 0.75%, plus workers for plantations and mines short of hands, from poor states, with the trip paid | free | anyone |
| Closed Borders | none | none | |
| Deportation | none | free | Marginalized are sent out, up to 2% a year |

**Migration abroad and its laws as built (2026-12-30)**

- A country's turn starts with people from abroad, out of the world's pool. Then its own leavers split: some stay in the country's pool and some go into the world's. Whoever waits there is counted in no state.
- **The part that goes abroad** is 15% × push × (how well people live where movers go ÷ how well they live in this state) squared, at most 90%. "How well" is average wealth, not wages: wages are in each country's own money, and wealth already counts prices and taxes.
- **What a country offers** is its states' pull × (its average wealth ÷ the world's) squared, with that ratio at most 1.75. Without that cap, small rich countries such as Canada took nearly as many as the USA.
- **Cultures:** a country takes a quarter as many of one that doesn't live there yet, half as many again of accepted ones, and half as many of Marginalized ones, where the law lets them in.
- **Laws** work as in the table below. The limit is a modifier, `immigration_limit`, so ideas and events can change it too. Encouraged Immigration also draws 50% more people. If every country had it, people 3 wealth levels poorer could leave.
- **Contract Labor:** an employer's need is what its plantations and mines are short of, at most 3% of the country's people a year. Peasants with wealth under 9 sign up in countries with open borders. They're all of their state's largest culture.
- **Not in the design:** a country with a single state, or one entirely occupied, can still lose people abroad.
- **Results after two years** (a year, on the stripped map): 240,000 people leave their country. The USA gains 141,000, Canada 21,000 and New South Wales 8,000. Britain loses 135,000, mostly Irish, and France 27,000. The aim was about 200,000 for Ireland and for the USA (Q184).
- **After 20 years** only about 55,000 a year still move abroad: Irish hardship has faded and few people elsewhere are both poor enough to go and rich enough to pay. The Irish are 4.05% of the USA instead of 3.27%, and 14.8% of Britain instead of 16.4%. Nobody is lost: the world's people and those on their way add up to within 1,000 of a run without it.
- **Nothing yet:** only Hawaii has Contract Labor in 1857, and it has no plantations or mines on the stripped map. Qing China is closed, so no Chinese leave.
- **Cost:** 1.1% of the tick.

**Encourage Settlement as built (2026-12-30)**

- Strat: put it on the Population tab of the States screen, together with population changes, with no new screen and no mockup, because that tab will be redone anyway.
- **What it does:** doubles the state's pull. The government pays 12 months of the state's wage for everyone who moves in, those who'd have come anyway included, as construction spending. With nobody coming, it costs nothing.
- **It ends** when it's stopped, when the state changes owner, or when it's full (land and jobs for fewer than 1,000 more people). It can't start in a state with under 500 people, which migration skips, or where the law lets nobody in and the country has no other state.
- **Stopping** doesn't cancel the bill for people who already came. It runs out on the country's next turn, so an order can't be stopped just before paying.
- **Result:** with orders in Kansas and Oregon for two years, Kansas grows from 54,000 to 105,000 people instead of 84,000, and Oregon from 49,000 to 64,000 instead of 58,000. A settler costs about £6 in the USA. All numbers are defaults for M14 (`global.settlement_*`).
- **The AI** doesn't use it.

**Order of work:** 1. in-game timing and `add_manpower` test (done), 2. population change (done), 3. homelands and assimilation (done), 4. the two sweeps within a country, and refugees (done), 5. abroad, laws and Contract Labor (done), 6. Encourage Settlement and Population Change on the Population tab (done). The numbers can only be tuned in M14: the map is stripped to subsistence, so there are few jobs to move for.

**Timing test (Strat, 2026-12-29):** in-game, 30 rounds of the two sweeps over every state took about 2 seconds, and 100 rounds of births and deaths about 1. So migration would add about 0.03 seconds to a month and births and deaths 0.01, while one `pops_update` of every state takes about 0.6. The log only counts whole seconds, so these are rough. `add_manpower` works on a single state, at once. The test is removed. The console can't set a global flag, only run scripted effects (`e <effect>`).

**First in-game check of the December work (2026-12-29, Strat's June 1857 autosave):** no math errors, and the game matches the simulator after one month: GDP within 0.5%, homes and land prices within 0.4%, forests and Tribal pops within 0.1%. Occupied states work: the four in the save are in India and southern China, and all four produce half as much as in the simulator, which has no such wars (Himachal's GDP follows a month later, because its market leader was counted first). Not covered: every screen, and deaths from overcrowding, because no populated state is short of homes yet.

**Answers (Strat, 2026-12-29)**

- **Q189.** A group's culture and religion: fine as proposed, but replaced by push, pull and two sweeps, which need no random draw.
- **Q190.** Assimilation by contact: yes, with homelands as in Victoria 3 (no assimilation there, people prefer to move in and not to move out), faster between similar cultures, resilient minorities such as Jews never wiped out, and tiny groups (under 1% or 100 people) trimmed at least once a year.
- **Q191.** Hardship and famine from history and events, and famine also by itself: yes.
- **Q192.** The slave trade gets built, but later, in a pass of its own over slavery.
- **Q193.** The laws' numbers are a good start.
- **Q194.** The timing test may go into `_economy_debug.txt`.
- **Q195.** `market_setup` fixed.

- **Q196.** Homelands at 25% instead of 30% as a start. Strat would rather define them by hand, so they're a list to edit.
- **Q197.** Romani and Domari are resilient too, and so are the Druze, by religion.
- **Q198.** Yes, a group that got newcomers this year isn't trimmed.

**Accepted cultures blend too (Strat, 2026-12-30).** Migration within a country would spread all of its cultures to every state, so Kansas would end up 1% New Yorker for good. Primary and Promoted cultures outside their homeland now join a larger Primary or Promoted culture of the same family in that state. At home they never do, so Manx stay Manx and Yankees stay Yankees in New England. Strat's rule named Promoted cultures. Primary ones are my addition, because the USA's Yankees are Primary.

- **Speed (defaults):** four times the ordinary rate (24% a year for the same group, 14% for the same family), times the larger culture's share of the state. It falls in a line to a twentieth of that at 10% of the state, and stays there above it (Strat: "to a crawl above 10%").
- **Under 1% of a state,** they join at once, newcomers or not. The year's protection for newcomers is for immigrants, who need it to grow.
- **The Amish** count as resilient now, or this would have absorbed them.
- **In the simulator,** Kansas after ten years has no New Yorkers or Appalachians left. Yankees (8%) and Southerners (6%) remain.

**Data fixed (2026-12-29),** in 1857 and 1870: Lebanon (553) is 47% Sunni and 45% Catholic (its Maronites) instead of 92% Sunni, and Hakkari's (1436) 7% Druze are Yazidi.

## Slavery and the slave trade (Strat, 2026-12-30)

Strat's idea: a slave trade of its own, driven by demand (few hands, much land, the New World) and not by migration's pull. States lose people to an enslavement rate, helped by Peonage. Money goes from buyers to sellers. Others can interfere, as Britain did with its West Africa Squadron and Brazil. Slavery holds wages down, gathers wealth, cuts demand and the use of machines, and brings poor health, no education and resistance.

**Laws**

| Law | New slaves | Imports and exports | Sales within the country |
|---|---|---|---|
| Slave Trade | yes | yes | yes |
| Colonial Slavery | in non-core states | no (changed 2026-12-30) | in non-core states |
| Legacy Slavery | born only | no | yes (Q199) |
| Gradual Emancipation | no, children are born free | no | no |
| Slavery Banned | everyone is freed at once | no | no |

**Answers**

- **Q199.** Legacy Slavery means no trading between countries; sales within the country are fine. There also have to be **Free States**, where nobody can be a slave, or the American North would fill up with slaves.
- **Q200.** Yes, employers pay for the food and clothes of slaves who work. This replaces Q12's "no cost". Strat: paying only for working slaves solves the issue.
- **Q201.** Yes, slaves without a job farm spare land, and the surplus is the upper class's.
- **Q202.** Yes, Tribal pops can be enslaved. Otherwise enslaving your own people is a terrible idea; now it trades future potential for money today.
- **Q203.** Slaves can take any working-class job, with no limit on the share. But only after the jobs on farms and in mines are filled, and those other jobs don't add to the demand for slaves.
- **Q204.** Keep the culture of imported slaves, and convert them into the matching marginalized culture, generically if possible. The share of marginalized cultures caps slaves at the start of the game only.
- **Q205.** Yes, African countries outside the economy lose people now, and the money is ignored until they join. (They joined on 2026-12-30.)
- **Q206.** Yes, patrols and one simple demand to end the trade for now.
- **Q207.** Yes. Bargaining power is a good system, and unions, companies and laws can change it too.
- **Q208.** Yes, freed slaves become peasants first, and workers when there's no land.

**Order of work:** 1. slavery inside a country: costs, jobs, land, births and deaths, laws, Free States, bargaining power (built 2026-12-30). 2. Enslavement and the trade, within and between countries. 3. Patrols and the demand (built 2026-12-30). 4. Resistance, education, migration and politics (built 2026-12-30).

**As built (2026-12-30), step 1.** The rules are Strat's, the numbers defaults for M14 (`_economy_setup.txt`, `pops_global_var_setup`).

- **Half of all slaves work,** against 35% of free people. The number of people in history didn't change, so there are 43% more slaves at work.
- **Jobs:** farms and mines (every RGO, logging included) get slaves first, then other industries. Free workers spread evenly over the jobs left.
- **Upkeep** is the basket of wealth level 5, about a tenth of a worker's wage in the USA at the start, and a quarter after five years, when wages have fallen. It's real demand, with sales tax. On idle land they grow four fifths of it themselves.
- **Idle slaves** take farmland before peasants do. What they make beyond their keep goes into the upper class's dividends.
- **Investors** price labour at what it costs in that state. Halving a farm's workers saves about a tenth as much where slaves do the work. Slaves without a job also count as free hands, so farms get built where they are.
- **Births and deaths** are their own: 55 births a year for each thousand. Deaths are up to 2.5 times as high for hard labour, on luxury plantations and in mines except for logging and farm goods. That gives about +12 a year for each thousand on cotton and grain farms and -26 where all of them do hard labour. The USA's slaves grow, and sugar islands' would shrink once they have plantations again.
- **Gradual Emancipation** frees 6% of those left and 2% of the original number a year: 8% in the first year, 39% left after ten. The law keeps no date, so changing it and back starts the count again.
- **Free States** (`free_state = 1` in the state's history): the 27 US states where slavery was illegal in 1857, California, Oregon and Washington included. Kansas, Nebraska, the Dakotas, New Mexico, Arizona, Nevada, Montana and Utah are left open. Kansas becomes one through its own event.
- **Freed slaves** stop working in part (half to 35%), the same as everyone else.
- **Bargaining power** runs from -1 to 1 and moves the band in which wages hold by up to 10 points. It's the modifier `labor_bargaining_power` minus the enslaved share of the workers. Low power also makes wages fall up to twice as fast when people are out of work, but never starts a fall by itself.
- **Content that ended `usa_slavery_law`** now also bans slavery in the economy (`slavery_abolish`), in 12 places. The old idea never reached the economy.
- **The CSA and the other breakaway countries** had only the old idea. Strat (2026-12-30): they get Legacy Slavery. All 16 countries with `usa_slavery_law` and no new law have it now, the Atlantic States included.
- **Fixed 2026-12-30:** Minnesota, Oregon and Washington weren't Free States at the start, because the flag sat in a dated block of their history files.

**As built (2026-12-30), step 2: enslavement and the trade** (`slave_trade_monthly` and `slave_world_update` in `_economy_main.txt`). The rules are Strat's, the numbers defaults for M14.

- **When:** every three months, on a country's migration turn.
- **What a slave is worth** to a state: what one saves on a hired worker's wage, less upkeep, for 48 months. So a state that pays high wages outbids others.
- **Which states want them:** those with farms and mines short of hands, plantations (cotton, luxuries, rubber) with hired workers, idle farmland, and deposits nobody mines yet. Idle land and deposits only count as far as the state is empty, because elsewhere there are people to hire. Plantations with hired workers were my addition, which Strat approved (2026-12-30): without it, a crowded island like Cuba would never buy anyone. Other industries add nothing (Q203).
- **How many:** a state buys at most a tenth of what it has use for in a year, and 2% of its population. It sells at most 5% of its slaves in a year, more the less they're worth there. A country spends at most a quarter of its investment pool on a turn.
- **Enslavement** follows the price. Where someone fetches 12, 0.5% of Tribal pops and 0.1% of free people of Marginalized cultures are enslaved a year. Twice the price is twice as many, and that's the most. Peonage doubles it for free people, and war adds half. Debt has no effect of its own, because peasants don't borrow (Strat agreed, 2026-12-30). Raids add hardship, so others leave.
- **Overseas** there's one world price. It rises when buyers want more than sellers can send, and nobody is sent without a buyer. 12% die on the way. Sellers get 30% of the price, and the traders, who are the buying country's upper class, keep the rest.
- **The money** comes out of the investment pool and goes into the upper class's dividends where the slaves came from. The government takes a tenth.
- **Countries outside the economy** lost people too, until they joined it (2026-12-30, end of this file).
- **Culture:** they keep theirs, and it becomes Marginalized in the country that bought them. Each year 3% take on the culture of the slaves born there, if the country has one (Afro-American, Guianan, Afro-Brazilian, Afro-Caribbean or Pardo). In Arabia nobody converts.
- **When nobody buys any more,** those still waiting are freed and join the world's migrants.
- **In the simulator:** in the USA about 22,000 to 27,000 people a year are sold from Virginia, Maryland, Kentucky and Tennessee to Texas, Arkansas and the Deep South, which is about what happened. Trade between countries is nearly nothing on the stripped map: Cuba has no plantations and no spare farmland, so it needs M14.

**As built (2026-12-30), step 3: patrols and the demand** (`slave_patrol_update` in `_economy_main.txt`, the Slave Trade decisions in `_generic_decisions.txt`, events economy.210 to 214). The rules follow the design Strat approved (Q206), the numbers are defaults.

- **Patrols:** a country that bans slavery can patrol at three levels, by decision. Each level needs 15 ships and costs 5 a month in base currency. Britain starts at level 2, which comes to about £200,000 a year.
- **What they do:** each level frees 10% of the people shipped between countries (Strat, 2026-12-30: my 4% was next to nothing, when these shipments were nearly gone by the 1850s), all patrols together 50% at most (Strat raised it from 30%, 2026-12-31). Buyers pay more for those who arrive, so they want fewer. Trade within a country isn't touched.
- **The freed** settle every three months as peasants in a colony of the country that patrols the most: Sierra Leone for Britain, otherwise its coastal colony in Africa with the most free land. Without one they join the world's migrants.
- **The demand** costs 50 political power, once per country every three years and once in six months in all. Any country in the economy that trades more than about 400 people a year can be asked. Since the tribal countries joined the economy, that includes the African traders.
- **Signing** brings a treaty, a national spirit with the modifier `slave_trade_banned`: nobody is enslaved or traded with other countries, but the country keeps its law and its sales at home. It can leave after five years. The treaty lapses when its own law ends the trade.
- **Refusing** lets the other side search its ships for five years: 15% more are freed for each level of patrols. It ends early with the patrols or with the trade.
- **The AI:** a small country asked by a great power signs about two times in three, less if it lives off the trade, and more once its ships are searched. After a refusal it searches in two cases out of three. Only great powers with 45 ships, a surplus and a harbor in Africa start patrols on their own.
- **Left for later:** compensation, joint patrols, treaties with African rulers, and refusing as a cause of a crisis or war. These wait for the treaty and crisis systems.
- **Old content:** the African focus content has ideas of its own about an "ENG blockade" (`AFR_transatlantic_supplier` and others). They aren't connected to this.

**Colonial Slavery changed (Strat, 2026-12-30):** internal trade only, because the trade across the Atlantic had nearly ended by the 1850s. My reading: Spain, Portugal and the Netherlands no longer buy from or sell to other countries, but people in their colonies can still be enslaved and sold between them. That's what sets it apart from Legacy Slavery. New modifier `enslavement_allowed` for that (Slave Trade and Colonial Slavery), while `slave_trade_allowed` now only means trade with other countries (Slave Trade). Cuba was the exception in history: it still imported people illegally until about 1867.

**As built (2026-12-30), step 4: resistance and what slavery does to everyone else** (`slave_resistance_monthly` and what follows it in `_economy_main.txt`, event economy.215). The effects follow the design Strat approved, the numbers are defaults.

- **Resistance** is 0 to 1 in each state. It starts at 0.1 and adds 0.35 times the enslaved share of its workers, 0.3 for hard labor, up to 0.15 for being bought and sold, 0.2 for hardship, 0.1 for a free state next door, 0.05 in a war and 0.2 under enemy occupation. Each level of Public Order Policy above or below the middle one takes or adds an eighth. It moves a tenth of the gap a month.
- **Slower work:** up to 25% less, from the same inputs. In the USA it's about a tenth. Buyers pay less for slaves who resist.
- **Escapes:** 0.5% a year times resistance, only to a state next door where nobody can be a slave, in this country or another. Those who get away are free there: peasants while there's land, then working class.
- **Revolts:** from 0.5 on, more likely the higher it is, one state at a time and at most one in a country every two years. 30% to 80% take part, work falls by as much, 1% of them die a month, and it fades within half a year. The government is asked: troops (money, 1% of the slaves there die, less resistance for a while), leave it to the owners, or free them (50 political power, the state becomes a Free State). AI countries mostly send troops.
- **Education:** peasants and the working class gain literacy and schooling more slowly, by the enslaved share of the workers. They don't lose any.
- **Migration:** a state draws up to half as many people, by the same share, on top of its low wages.
- **Politics:** what slaves earn their owners gives slaveholders influence (`slave_power`, 0 to 100). It strengthens the landowners and stands behind the slavery law and Racial Segregation. Nothing reads it until the politics rework.
- **In the simulator:** resistance is 0.3 to 0.5 in the American South, highest in South Carolina and Mississippi, and nobody revolts there. Sugar islands and mines with hard labor will be above 0.5 once M14 gives them plantations. Slaves earn their owners about 17% of US GDP at the start.
- **Left for later:** revolts that win a country of their own (Haiti), and slaves joining an enemy army. These wait for the crisis and war systems.

## Tribal countries join the economy (Strat, 2026-12-30)

Every country now takes part except AFR and UCT, as Strat planned in Q154. The check `is_tribal_tag` is gone, and `is_non_player_tag` (AFR and UCT) took its place.

- **Who joined:** about 160 countries, most of them small: the African states, Native Americans, Siam, Vietnam, Morocco and others with `has_afr_empire_mechanic_system`. That variable still runs their other mechanics.
- **How they do:** like other poor countries on the stripped map. Prices, GDP and budgets settle the same way as in Nepal or Persia.
- **Speed:** they doubled the number of markets to 237, and the work of the monthly and weekly ticks rose by 85%. Most of it was comparing each market with every other. A Closed Economy alone in its market can't trade, so the weekly trade tick now skips it, unless a player owns it (`market_stays_home`). No result changes. What's left is 46% more work than before they joined.
- **The slave trade:** African traders now enslave, sell at home and send people overseas on their own migration turn, and the money goes to their upper class. The rule for countries outside the economy is gone. A country saves up its share of what buyers want and then sends all it can (`slave_shipment`), or each buyer would get people of a hundred cultures.
- **Demands:** Britain can now ask African countries to end the trade.

## Budgets balanced before M14 (Strat, 2026-12-31)

In month 1, 304 of 332 countries lost money. The causes: only 10% of taxes were collected, a soldier cost the same everywhere (an Afghan more than a Briton), ships cost about five times too much, services had a rich country's price per head, and contracted factories cost £0.1M a month each. The targets are 1850s budgets as shares of GDP, all levels of government together: about 10% for Britain, 3 to 4% for the USA, 8 to 11% for the large European countries and 2.5% for China.

**Strat's answers:**

- Base tax efficiency is **100%**, and it can go up to **200%**. Income tax rates were cut to a quarter and other base rates by about half to make room, and some efficiency modifiers were cut too.
- Services cost **both** a sum per 1,000 people and a percent of GDP, because a base level of care may be too expensive for a poor country.
- Budgets include local government. Tariffs rise with collection. Flat income modifiers go (population laws, Britain's empire), except Russia's vodka. The administration, order, education and healthcare cost modifiers work now, and only content uses them, not laws.
- `per_c` modifiers became `per_kc`: pounds a month for each 1,000 people.
- Starting wages by country, and starting tax laws: Britain Moderate, the USA, China and Mexico Minimal, the Ottomans Low.
- Starting budget levels by country. Britain's education is Very High. The others are flexible, and mine are estimates.
- This gets **another look during and after M14**. The point is that M14 starts from something reasonable.

**As built** (numbers are my defaults, constants in `_economy_setup.txt`):

- **Collection:** `tax_efficiency_factor` 1, less under old-fashioned bureaucracies (Hereditary -0.3, Venal -0.2, Patronage -0.1, Appointments -0.05). `global.income_tax_base_factor` 0.25, `global.tariff_base_factor` 0.5.
- **Military:** land units use goods by GDP per head (`military_upkeep_share`), ships a fifteenth of their listed goods, contracted factories cost £0.02M. Building HOI4's buildings still costs £0.1M a factory (`global.state_building_factory_cost`).
- **State land** gives half its rent, times collection.
- **The AI** spends more on services, then lowers taxes, once it has saved over a year of revenue.
- **Result on the stripped map:** 130 of 303 countries lose over 1% of GDP in month 1, and 80 after a year. Revenue is close to history. What's left is mostly armies, navies and officials' pay, which are set for economies the map doesn't have yet.
- **Fixed after Strat's first look in-game (2026-12-31):** on day one every army cost its full price (Afghanistan £81K a month, Iran £95K), because upkeep divided GDP by a price level that startup hadn't set yet. GDP is in real pounds, so it needed no price level. Poll taxes and tax bands also had no average income on day one. Day one is still worse than month 1 (220 countries lose over 1% of GDP, then 130), because the AI hasn't adjusted its budgets yet.

## M14: the 1857 map (Strat, 2026-12-31)

First stage: the UK, the USA and Britain's empire. Q209 to Q232, with Strat's answers:

- **Q209. The rest of the world meanwhile:** a rough fill. A script gives every other country simple industries from its population and tech, in marked blocks that are replaced region by region later. **Sub-Saharan Africa gets next to nothing**, except its really large or advanced countries (Sokoto, Ashanti, Ethiopia and the like). The same goes for Native Americans and islanders, but not for Morocco or Siam.
- **Q210. The empire:** everyone in Britain's market. Nepal and Burma have their own markets, so they get the rough fill.
- **Q211. Britain's industry sizes** come from the doc's workers, plus the 1.39M domestic servants the targets left out, in urban centers. Methods and techs are then balanced around the historical population and production. **Keep production on the low side**, because other bonuses add to it.
- **Q212. GDP a year:** UK £665-800M, USA £820-980M, India £450-550M. The USA stays about 25% richer per head than Britain.
- **Q213. Where the data lives:** the **history files are the source of truth**, because later start dates will overwrite each state's industries. A CSV can sit beside them, with scripts that read from and write to the history files.
- **Q214.** Test industries and old commented-out sizes go in every state that's rebuilt.
- **Q215. Normal year:** 1855-56 for India, fiscal 1857 for the USA with a normal Louisiana sugar crop.
- **Q216. The Panic of 1857:** the USA starts with its real weaknesses, and **an event triggers the panic**. It's months after the start, so a rail is fine here (an exception to the rule against announcing crashes).
- **Q217, Q218.** Figures for US states from the 1860 census, scaled back to 1857. Researched estimates for the other colonies.
- **Q219. India's artisans:** *some* industries stand for them, but poor economies stay **simple and hard to industrialize**. Starting with a lot of industry would let them upgrade straight to modern industry. This holds for other poor countries too.
- **Q220. Opium** is luxuries, indigo and salt are chemicals. Saltpeter, guano and the like can be chemical deposits (Peru's guano islands were a huge one).
- **Q221.** Ceylon's, Malta's and the Ionian Islands' populations are looked up, double-checked and fixed.
- **Q222. Deposits:** known ones sit a little above what's worked in 1857, and later finds are potential deposits.
- **Q223. Farmland** is reviewed too, by what makes sense, the US figures included.
- **Q224. Railways and ports** are sized by what the economy needs, and history splits them between states.
- **Q225. Switches:** debt comes on once the UK, the USA and the empire hold steady for 60 months, the economic cycle after the whole world is rebuilt.
- **Q226. Starting debt:** £800M for Britain. Other countries' debts are corrected from the pounds in their own comments (an old conversion made them about 14% too low).
- **Q227. Money:** the formula of 12 months of GDP stays, and countries start with gold reserves.
- **Q228. Companies:** from Van's research (`great_power_companies_1857.md`, `secondary_power_companies_1857.md`), whose counts are about right. State companies of the same type are merged unless that makes no sense.
- **Q229. Factories and dockyards:** about what the old map had, made by industry. War balance depends on them.
- **Q230.** Method changes go to Strat as one list of sheet values after the first full run.
- **Q231. Done when:** 60 steady months, GDP within Q212, most goods at 0.5 to 2 times base price, unemployment under about 10% in the UK and USA, budgets that can be balanced in the UK, USA and India, and a new game checked by Strat.
- **Q232. Order:** rough fill, UK, USA, India, other colonies, then debt, money and companies, then the panic. Strat sees tables for major and secondary countries only, and tries the game after the UK.

**After the tables (Strat, 2026-12-31):**

- **Farming:** Britain had too much for its people and the USA too little. The doc's 3M farm workers for Britain and Ireland include the Irish peasants, which the draft counted twice. The land the USA lacks comes with its own stage.
- **Land and deposit quality:** 1 is ordinary, and the range is 0.5 to 2.0, with 2.0 only for truly exceptional states (the Nile, Iowa, Illinois, Nebraska, Upper Michigan's ores).
- **Method outputs** are rounded to the nearest 0.1. Until Strat enters them in the sheet, `PENDING` in `generate_pm_data.py` puts them in. A value counts only while the sheet still has the old number.
- **Factories:** keep the old map's military factories and dockyards. Civilian ones matter less. Countries well below get a bonus (`manufacturing_base_bonus`) and their own split, in a `# >>> 1857 factories` block in their history.
- **Ceylon and Jaffna** go from the Raj to Britain. The Raj has no core there any more, and its existing decision can still claim one.
- **Populations (Q221):** Malta 130,000, the Ionian Islands 235,000, Ceylon 1,334,000 and Jaffna 437,000.
- **Prices start at base** instead of snapping to their targets at startup, and startup has two settling rounds for incomes, demand and dividends. Without them the first months' demand was far too low.

**After Strat's look at the first stage (2026-12-31):**

- Britain's growth is fine as long as it's without techs. It is: the simulator researches none.
- Sectors start at **100% use** instead of 80 to 90%. The lower start was there to stop an early collapse, which the balanced map no longer needs.
- South Australia gets its copper.
- The USA, India, the other colonies, debt, money and companies are done in one go. The Panic of 1857 waits for design answers.

**The Panic of 1857 and economic crises (Strat, 2026-12-31):**

- **Q233.** The panic acts on real figures: banks, share prices, investor confidence. The old Panic ideas go, and so do the events that closed random industries.
- **Q234.** The USA starts with its real weaknesses: indebted railways and western companies, stretched banks, a stock bubble of about 60 to 70.
- **Q235.** It always comes, but how bad it gets depends on what the player fixed in the months before.
- **Q236.** It fires on the same date in every game: 5 September 1857, day 117, as before, without the random day.
- **Q237.** Players answer with the controls that exist (suspending gold, bank bailouts, borrowing), and the old tax relief and bankruptcy protection stay.
- **Q238.** It spreads by loans to, companies in and trade with the USA, to Britain a month or two later. Nobody gets a fixed idea.
- **Q239.** US GDP 8 to 10% lower at worst, with recovery during 1859. The Northwest and New York are hit hardest, the South lightly.
- **Q240.** Wheat prices aren't scripted. Building the rest of the world's economy may fix them.
- **Q241.** The panic is part of a **generic system** that content can use to cause an economic crisis, above all for 1873 and the Great Depression.

**As built** (numbers are my defaults, constants in `crisis_global_setup`): `economy_overview.md`, section 5, and the recipe for content in `Vision/world_systems_design.md`, section 10. The two decisions are open to every country in a crisis. Buchanan's government seldom takes them, but can. The South's incomes fall about as much as the North's, because cotton sells less abroad, but it loses far fewer jobs.

**The rest of the world (2026-12-31, my calls while building it):**

- **Every country** is built to the same rules as the first two stages: Q209, Q211, Q219, Q222 and Q224 hold for all of them.
- **Trade** isn't modelled by hand. Each market makes what it needs, apart from what the country really bought or sold abroad in the 1850s.
- **Factories:** hand trades would have given China, Austria and Russia far more factories than the old map. They get a penalty, as others get a bonus (Q229).
- **Shares** can't make a bubble in the first two years, because companies' profits are still settling.
- **Open: the economic cycle** (Q225). It stays off, because it now makes things worse: `milestones/M14_startup_balance.md`, third stage. My recommendation is to let it only name what's happening (boom, downturn, recession) from real growth and the crisis system, without confidence effects of its own. The other way is to delete it.

**After the first playtests of the 1857 map (Strat, 2027-01-01):**

- **The economic cycle goes on, with its modifiers.** My recommendation to make it a label only was turned down. It can be tuned.
- **Tariffs** get controls on the Trade screen for now.
- **No yellow text in events.** It can't be read on their paper. Tooltips keep it.
- **Known deposits don't stop prospecting,** and construction shouldn't block more construction.

**What was wrong, and how it was fixed** (the numbers are my defaults):

- **Prices fell at once and GDP with them.** Building work stopped after the start, and demand for its goods with it. Investors now spend what they have over some months, work starts out under way, upkeep of plants buys goods, and some farms and forests were resized.
- **Inflation** had three causes. Money was compared with GDP at current prices, so falling prices looked like too much money: it's compared with output at constant prices now. Countries started with no loans, and now start with some. A country that lost land kept all its money.
- **Foreign debts grew 16 times** within a month, which made Spain and Latin America bankrupt. Script read the lender's exchange rate through two scopes (`country:market_leader:exchange_rate`), which is silently 0 in HOI4. All such reads are gone.
- **US companies failed before the Panic** because one unpaid bill made a company insolvent.
- **Manufacturing bases:** the penalties from M14 never worked, because a temp doesn't outlive its line in a history file. They're gone: workshops without machines count for a fifth instead.
- **Wood:** about a sixth more forest in use, and forests feed more logging.

**Bonds, insolvency and government debt (Strat, 2027-01-01):**

- **Light bonds:** one total and one rate for each company, railway sector and port sector. No bond is tracked by itself.
- **Reorganization is open to every country for now.** Before, only the Debt Restructuring law allowed it.
- **Railway booms, captured regulators and overbuilding** are written down in `milestones/backlog.md`, not built.
- **Government borrowing and repaying** had to work, abroad and to the last pound, in a fresher menu.
- **Labels are titles:** "Severity:", not "How bad it is". Descriptions are as short as they can be.

**What the research says about bankruptcy laws** (sources: the economic history encyclopedia at eh.net on US bankruptcy law, Wikipedia on US bankruptcy history, debtors' prisons and peonage, and Daggett's *Railroad Reorganization* of 1908. The dates marked (?) rest on one source or a summary):

| What | When |
|---|---|
| Liquidation and discharge in one law | US 1800, 1841 and 1867, each repealed within a few years, and 1898 for good |
| Courts run an insolvent railway and its debts are rearranged | US from 1846 (?), the Erie in 1859–62, routine by the 1870s. Britain 1867 for railways and 1870 for other companies (?) |
| A general law for reorganizing companies | US 1933–34 and 1938 |
| Payment plans for households (Chapter 13) | US 1933–38 as wage-earner plans, in today's form since 1978 |
| Debtors' prison ends | US states 1821–49, France 1867, Northern Germany 1868, Britain 1869 in most cases |
| Peonage ends | US 1867 by law. In Latin America it lasted into the 20th century |

**What follows from it** (my calls, Strat can change them):

- **Creditor Liquidation and Bankruptcy Discharge stay two laws.** Real laws often did both, but the two favor different people. One recovers more for lenders. The other frees debtors and brings more new companies, and makes loans a little dearer.
- **Reorganization isn't tied to a law.** Courts did it case by case decades before any statute. Debt Restructuring (from Horizontal Integration, 1875) makes it a third shorter and easier on the company's value, and gives households payment plans. Chapter 13 needs no law of its own.
- **What the laws do:** Peonage and Debtors' Prison let households borrow more, because lenders can force them to pay, and discourage new companies. Discharge frees households of half of what they can't pay.

**As built** (numbers are my defaults, constants in `_economy_setup.txt`): `economy_overview.md`, sections 4 and 5.
