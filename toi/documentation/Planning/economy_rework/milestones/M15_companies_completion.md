# M15: Shares and capital markets

**Spec:** §19, §21.3. **Depends on:** M10, M11, M13. **Questions:** Q40, Q66, Q127, Q128, decided; [ui_planning.md](../ui_planning.md) UQ12 and UQ23, decided 2026-11-14; [decisions.md](../decisions.md), "M15 and M16". **Status:** done in the simulator 2026-12-22, in-game check to do. See "Built" at the end.

**Order:** after M13 and before M16, M17 and M14. Strat added it on 2026-11-14 (UQ23), after the milestones were numbered, and balance stays last. On 2026-11-16 Strat split the companies work after M10 into three milestones (Q127): this one, [M16](M16_company_strategy.md) (company strategy) and [M17](M17_branches_and_influence.md) (branches and influence). This file kept its name.

## Goal
Give M10's companies owners and a share price. M10's companies earn, invest from retained earnings, get founded and fail. This milestone adds shares and the stock market, so companies can raise equity, be bought into, and reorganise instead of failing. The economy window already has greyed places for it (ui_planning.md §5.3's financial markets, §5.4, and §7's Global → Companies), so finishing a part means switching its place on.

## Exists now
- **After M10:** companies as owner slices beside the generic owner, national accounts, investment through the M09 tiers, founding by incorporation, liquidation and the player bailout. A public company works like a private one. All of a company's dividends go to its HQ state's upper class, or to the treasury for a state-owned company.
- **After M11:** company loans from the bank, and defaults written off against bank capital (spec §19.2).
- **After M13:** the insolvency laws (`insolvency_law_tokens`).
- **From Macro → Companies (2026-12-22):** nationalizing, privatizing, founding a state company, grants, closing one down and a bankruptcy policy, all without shares. `company_equity_calc` prices a company at its plants and savings less its debt. Shares need to replace that price, and Buy Shares, public companies, the stock market and the complacency warning have grayed places on the tab.
- **Strat's notepad** (`toi/documentation/Strats_notepad_while_hes_at_uni.txt`, "Failing Companies"): Chapter 11 reorganisation, which M10 left for when shares exist.
- **[Company_System_Design.md](../Company_System_Design.md)** (Strat, 2026-11-16): the ownership buckets, valuation, company types, Chapter 11, buybacks and treasury stock. Older than the spec, which wins where they differ (Q128).

## Build
1. **Shares and ownership.** Each company has shares outstanding, in four buckets: private investors, the state, creditors and the company itself (treasury stock). Private shares are held by the general pool and the HQ state's upper class (Q128). Dividends go to holders by share, so a founded company's dividends start reaching the general pool, which subscribed its capital (Q136).
2. **Equity issuance:** a company raises capital by selling shares, beside retained earnings (M10) and bank loans (M11). Private companies raise from retained earnings and loans only, public ones also by issuing shares (Q128).
3. **Valuation and the stock market**, one per market, not per country (Strat, 2026-12-22): a share price from the valuation formula (assets + trajectory + margins + modifiers); a market index, market capitalisation, volatility, and top gainers and losers.
4. **Speculation and bubble risk** (0–100), read by the financial warnings and Financial System, and able to end in a crash that hits banking confidence.
5. **Buybacks and treasury stock.**
6. **Reorganisation** (Chapter 11, Q66), gated by the insolvency laws, as the alternative to liquidation: dividends suspended, throughput bonuses halved, no expansion, a valuation hit, some assets sold and shares passed to creditors, who sell them back over time. The design document's figures are starting ranges to tune (Q128): a 35–60% valuation hit, 15–40% of non-core assets sold, and 20–50% of the equity to creditors, sold back over 12–36 months. Its anti-cheat rules and reputation penalties for repeat bankruptcies replace M10's 5-year bailout limit.
7. **The player's company actions** that need shares: buying a stake. A bailout can then take a state stake instead of being a grant (Q141).
8. **UI:** switch on the M15 parts of ui_planning.md (§8, With M15).

## Open questions
None left. A company's value and its plants' value stay separate (Strat, 2026-12-22): the first sets its share price, the second its debt limit and insolvency.

## Done when
- Each company's shares add up to 100%, and dividends reach holders by share.
- In the simulator, share prices follow company results, and the index and bubble risk rise in a boom.
- Under a reorganisation law, a failing company reorganises instead of being liquidated.
- Every M15 part of the economy window shows live figures.

## Built (2026-12-22)
All in `_economy_companies.txt`, except where noted. Constants are in `_economy_setup.txt`, under "Shares and the stock exchange (M15)".

| Part | Effects | How it works |
|---|---|---|
| Shares | `company_shares_split`, `companies_update` | A company starts with 100K shares, held by investors (the investment fund's and the HQ's upper class's), the government, the banks and the company itself. Dividends go out by share, and its own shares get none |
| Value | `company_valuation_update` | Equity (plants and savings, less debt and the construction still to pay) × (1 + margin, growth and research terms). A public company's also moves with its market's mood |
| Stock exchange | `stock_market_monthly` | One per market leader: an index chained from 100, 13 months of history, total worth, volatility, top gainer and loser, mood and bubble risk (0–100) |
| Crash | `stock_market_crash` | Possible each month above a bubble risk of 50. Prices fall below what companies are worth, banks lose confidence, and `stock_market_slump` or `stock_market_crash` lowers investor confidence for a year. `economy.201` tells players |
| Going public, share sales, buybacks | `companies_capital_monthly`, `company_issue_shares`, `company_buyback` | Buyers pay from the investment fund |
| Government stakes | `company_stake_quote`, `company_buy_stake`, `company_sell_stake` | A tenth at a time, from and to investors. A bailout gives new shares (`company_bailout`) |
| Reorganization | `company_reorganize_check`, `company_reorganize`, `company_reorganize_end`, `companies_restructure_monthly` | 6 to 24 months: half the interest, half the bonuses, no dividends, plants sold. At the end, debt above 40% of its plants is written off for 20–50% of its shares, which the banks sell over 24 months. Once every 5 years. Bailouts keep their own 5-year wait |

**Differs from the plan above:** private companies never sell shares except by going public, and the design document's "reputation" is a hit to the company's value that fades over time.

**Verification:** `python tools/test_m15.py` in `redux-eco-sim/` has 17 cases for M15 and M16, all passing, including one that reads the UI's figures. The M11 and M13 suites pass. M12's `eligible_exchange_weights` fails, and fails the same way on the commit before this work. A 60-month run (`runs/m15_final` against `runs/m15_base`, `watches/m15.txt`) has the same 243 errors and 351 warnings as before, all old. Script cost is about 0.3% higher.

**For M14:** on the stripped map Britain's exchange has 2 to 8 companies, so its index swings hard (100 → 143 → 53 → 291 over five years, with one crash).
