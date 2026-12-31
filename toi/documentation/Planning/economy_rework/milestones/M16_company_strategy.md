# M16: Company strategy

**Spec:** §19. **Depends on:** M10, M15. **Questions:** Q127, Q128, decided 2026-11-16; [ui_planning.md](../ui_planning.md) UQ12; [decisions.md](../decisions.md), "M15 and M16". **Status:** done in the simulator 2026-12-22, in-game check to do. See "Built" at the end.

**Order:** after M15 and before M17 and M14. Strat split the companies work after M10 into three milestones on 2026-11-16 (Q127).

## Goal
Make companies behave differently from each other and from the generic owner. M10's companies all keep the sectors' retained share, invest in their own industry first in each tier, and differ only by the bonuses history and content give them. This milestone gives them strategies, departments, research and mergers, so market share follows from how a company is run.

## Exists now
- **After M10:** a base throughput bonus in a company's primary industry (`global.company_throughput_bonus`), per-company throughput, output and input factors (`global.company_*_factor@`), and the sectors' retained share for every company.
- **After M15:** shares and valuations, which price mergers and acquisitions.
- **[Company_System_Design.md](../Company_System_Design.md)** (Strat, 2026-11-16): modes, departments and R&D, vertical and horizontal integration, mergers and acquisitions from 1857. Older than the spec, which wins where they differ (Q128).
- **Strat's notepad and UQ12:** five behaviour states and complacency.

## Build
1. **Behaviour states** (Q128): rapid growth, monopolisation, expansion, optimisation and crisis management. Each sets how a company spends its retained earnings, its retained share, and whether it closes loss-making plants (M10's companies only shrink through capacity decay, Q134).
2. **Complacency** (0–100%, Q128): high means more dividends and less risk-taking and R&D. State backing raises it, and a state-owned company is also less efficient (§4 of the design document).
3. **Departments:** one industry focus each, so a company can work more than its primary industry, with vertical and horizontal integration bonuses.
4. **Research and development:** spending that buys throughput, output, input and construction bonuses on the company's own slice (the M10 factors), and progress toward a tech bonus.
5. **Mergers and acquisitions**, started by companies (Q128): horizontal, vertical, and hostile takeovers, priced from M15's valuations. The player's force-merger and block-merger controls stay content (Q51).
6. **UI:** switch on the M16 parts of ui_planning.md.

## Open questions
None left. Answered on 2026-12-22:
- **Tech bonus:** a breakthrough is a one-time research bonus for the country. The rest of a company's research helps only its own plants.
- **Complacency** rises with market share, being the biggest, steady profits, grants and government ownership. It falls while a company is young, loses money or loses ground.
- **Know-how:** a company's own. National know-how stays in the backlog.
- **One company owning everything:** laws limit how much of a market it can buy, and complacency wears a big company down.

## Done when
- In the simulator, companies in different behaviour states spend and grow differently in the same sector.
- R&D and departments change a company's margin against the generic owner's in the same sector.
- A merger combines two companies' holdings, debt and treasuries.

## Built (2026-12-22)
All in `_economy_companies.txt`. Constants are in `_economy_setup.txt`, under "Behaviors (M16)".

| Part | Effects | How it works |
|---|---|---|
| Behaviors | `company_behavior_update`, `company_order_behavior`, the `global.company_behavior_*` lists | Rapid growth, monopolization, expansion, optimization and crisis management. Each sets what the company keeps, what it spends on research, the worst opportunity it builds at, the cash it wants first and the savings it holds. It keeps one for at least 12 months. A crisis overrides everything, orders included |
| Complacency | `company_strategy_monthly` | 0–100. Takes away up to half of the 10% bonus and half of what it keeps (80% if public), and slows research |
| Departments | `company_department_add`, `company_related_check`, `companies_fund_tier` | Up to 4 opened, more through mergers. Up to +10% throughput for its share of the market, and up to −15% inputs for what its other departments supply |
| Research | `company_strategy_monthly`, `company_breakthrough_reward` | Spending builds know-how, which ages 1% a month and gives up to +10% throughput, +10% output, −10% inputs and +30% construction speed. It also fills the breakthrough bar. `economy.202` tells players |
| Mergers | `companies_acquire_monthly`, `company_takeover`, `company_merge`, `company_buy_plant`, `company_share_limit_calc` | Rivals, suppliers and customers in its own country, at 30% over their value, or 60% when they don't agree. Paid in cash, then loans, then new shares if it's public. A company after a monopoly also buys plants from local owners |

**Verification:** see [M15](M15_companies_completion.md). In the 60-month run Britain ends with 4 companies instead of 7, since they merge, and its GDP is 10% higher.

**For M14:** how often companies merge. On the stripped map there's little else to buy.
