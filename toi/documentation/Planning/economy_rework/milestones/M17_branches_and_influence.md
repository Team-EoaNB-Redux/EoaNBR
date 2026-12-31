# M17: Branches and influence

**Spec:** §19, §21.3. **Depends on:** M10, M13, M15, M16, and the politics rework's interest groups. **Questions:** Q127, Q128, decided 2026-11-16; [decisions.md](../decisions.md), "M17". **Status:** done in the simulator 2026-12-23, in-game check to do. See "Built" at the end.

**Order:** after M16 and before M14. Strat split the companies work after M10 into three milestones on 2026-11-16 (Q127).

## Goal
Let companies work abroad and in politics. M10's companies hold capacity only in their own country: a holding in a state their country no longer owns passes to the new owner's generic owner (Q135), and they invest only in their country's states (Q132). This milestone gives them branches abroad, under the foreign direct investment law, and political weight at home.

## Exists now
- **After M10:** companies headquartered where they were founded, holdings only at home.
- **After M13:** the foreign direct investment law, five levels in the politics rework's `foreign_direct_investment_tokens`, ending in `law_foreign_concessions` (Q128).
- **[Company_System_Design.md](../Company_System_Design.md)** (Strat, 2026-11-16): FDI branches, a four-level law ladder with exclusive economic zones as a decision, and political interactions. Older than the spec, which wins where they differ (Q128).

## Build
1. **Foreign branches:** capacity owned abroad, with the revenue from each branch, the investment into it and its valuation, within what the foreign direct investment law allows. Holdings abroad then work for their company instead of passing to the generic owner (Q135).
2. **Concessions** (Q128): the law's last level, where foreign companies may dominate local ones. It stands for the design document's chartered zones.
3. **Profit repatriation**, and **nationalising a branch.**
4. **Lobbying and interest groups:** companies fund interest groups and lobby for laws.
5. **State-issued monopolies.**
6. **UI:** switch on the M17 parts of ui_planning.md.

## Open questions
None left. Strat answered on 2026-12-23 ([decisions.md](../decisions.md), "M17"):
- **Dividends** are split, mostly by how much the company gets to send home. Profit is taxed where it's earned, and the income tax on dividends where they end up.
- **Branches aren't on the stock market.** Only the company is. A branch that's cut off from its parent becomes a company of its own, and can be listed then.
- **A branch counts as a company slice** in the host country's sectors.

## Done when
- In the simulator, a company invests in a foreign state its law allows, and the branch's profit reaches its HQ.
- Nationalising a branch passes it to the host's generic owner or a state-owned company.

## Built (2026-12-23)
All in `_economy_companies.txt` unless named. Constants are in `_economy_setup.txt`, under the three "(M17)" headings.

| Part | Effects | How it works |
|---|---|---|
| Branches | `companies_abroad_monthly`, `company_branch_open`, `company_branch_quote`, `company_branch_build`, `company_branch_buy` | A branch is a company record of its own in the host country (`company_type_branch`), so the host's accounts, sectors, corporate tax and banks treat it like any company there. `company_parent@` and `company_branches@` link it to its parent, whose name, strategy and know-how it uses. One branch per country, eight per company |
| Where they go | `company_abroad_look`, `open_tier@` / `open_state@` and list 6 in `_economy_investment.txt` | Local investors choose first. A foreign company takes the best place they left, or asks a country where its goods sell well, which then keeps the first place it finds for it that month |
| Laws | `company_foreign_law_calc`, `company_foreign_room_calc`, `foreign_company_limit` and `profit_repatriation` in `_internal_politics_tokens.txt` | How much of an industry foreigners can hold, and how much of a branch's dividends can go home. Foreign Concessions lifts both limits |
| Sending profit home | `company_branch_repatriate` | Out of what's left after the host's corporate tax. It's the parent's income next month, with no second corporate tax. The rest stays with the upper class where the branch is |
| Losing a branch | `company_nationalize`, `company_branches_cut_off`, `company_branch_sell`, `company_move_holding` | Nationalized: state-owned, the parent gets the price, and its country's opinion drops. Cut off or sold: an independent public company. A company's plants in a state that changes hands go to its branch in the new country if the laws there allow it |
| Lobbying | `company_lobby_monthly`, `company_law_pick` | A share of profit builds influence (0–100). The company funds one interest group (`ig_*_strength_modifier`) and backs one law (`law_lobbying@`). Neither changes politics yet: that waits for the politics rework |
| Monopolies | `company_grant_monopoly`, `company_revoke_monopoly`, `market_monopolies_update`, `economy.203` | Nobody else but the government can build in the industry, its goods cost up to 25% more, and the holder pays 5% of its revenue there to the treasury. Companies with influence ask for one |
| UI | see [ui_planning.md](../ui_planning.md) §5.4 | Foreign owners and branches on Macro → Companies, and Influence, Monopoly and Foreign Branches on the Strategy tab |

**Verification:** `redux-eco-sim/tools/test_m17.py`, 18 cases. In the 60-month run on `world_1857_eng.txt` (`runs/m17_final`), errors and warnings match the run before M17 (243 and 351), Britain's GDP is 2% higher and the USA's 5% lower. The simulator got a `transfer_state` effect for this.

**In-game check 1 (2026-12-23):** played to September 1857. Powell's Steam Coal opened a branch in New Brunswick by itself and is building 0.62 levels of coal there. No math errors. Fixed after it: two modifiers missing from the synchronized tokens, and a logged array error when content removes an industry a state doesn't have. The `random.12` event is gone: its "investor" cotton farm was billed to the government.

**Left out:**
- Money sent between countries doesn't move gold reserves (`currency_flows_update`). Foreign loans don't either.
- The AI opens branches and grants monopolies companies ask for. It doesn't nationalize branches or end monopolies.
- Granting a monopoly has no political cost.

**For M14:** how fast companies go abroad, and how much influence they build up. Nearly every number here is a default nobody has judged in-game.
