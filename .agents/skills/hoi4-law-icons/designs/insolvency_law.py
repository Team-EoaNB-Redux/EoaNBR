"""Designs for insolvency_law. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, mask, oval, place
from motifs import (
    at,
    bars,
    box,
    chain,
    coin,
    cuff,
    cycle,
    doc,
    frame,
    gavel,
    house,
    pound,
    shackles,
    shovel,
)


# Peonage
@frame(0.97, 63, 64)
def law_peonage():
    at(shovel, 34, 62, 0.94, -18)
    chain(48, 34, 76, 58, 3, 4.2)
    at(cuff, 42, 28, 0.62)
    at(coin, 84, 82, 0.72)


# Debtors' Prison
def law_debtors_prison():
    P(box(28, 26, 100, 102), 40, 1, 0.4)
    at(coin, 64, 64, 0.78, 0, pound, 185)
    at(bars, 64, 64, 1.06, 0, 3, True, 128, (-28, 28))


# Creditor Liquidation
@frame(0.92, 64, 52)
def law_creditor_liquidation():
    at(house, 50, 74, 0.84)
    at(gavel, 84, 46, 0.86, -44)


# Bankruptcy Discharge
@frame(1, 69, 67)
def law_bankruptcy_discharge():
    at(doc, 52, 58, 0.92, -4)
    at(shackles, 78, 92, 0.78, 0, True)


# Bankruptcy
def law_bankruptcy():
    # split coin
    for s in (-1, 1):
        with place(64 + 7 * s, 66, 9 * s):
            m = mask([0, -60, 6, -30, -5, -12, 6, 8, -5, 26, 3, 60, 70 * s, 60, 70 * s, -60])
            P(mask(oval(0, 0, 47)) & m, 160, 2.2, 1, bulge=10, shadow=1.6)
            P(mask(oval(0, 0, 38)) & m, 108, 1, 0.4)
            line("M 16 -14 Q 14 -27 2 -27 Q -10 -27 -10 -13 Q -10 -6 -7 2 Q -3 15 -15 23.5 L 18 23.5 M -17 1 L 9 1", 7.5, 205, b=1.6, edge=0.6, clip=m)


# Debt Restructuring
@frame(0.92, 64, 64)
def law_debt_restructuring():
    at(cycle, 64, 64, 1.12, 0, 2)
    at(doc, 64, 64, 0.6)
