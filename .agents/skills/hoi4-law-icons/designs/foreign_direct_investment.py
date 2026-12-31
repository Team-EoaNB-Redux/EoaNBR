"""Designs for foreign_direct_investment. Shared motifs live in scripts/motifs.py."""

from bronze import place
from motifs import (
    at,
    briefcase,
    chain,
    coin,
    derrick,
    doc,
    flag,
    frame,
    handshake,
    note,
    padlock,
    prohibit,
    stack,
)


# Foreign Investment Banned
@frame(0.98, 64, 64)
def law_foreign_investment_banned():
    at(briefcase, 64, 62, 0.78)
    at(prohibit, 64, 64)


# Capital Controls
@frame(0.96, 64, 63)
def law_capital_controls():
    at(note, 64, 62, 1.08)
    chain(10, 34, 118, 92, 9, 3.6)
    chain(118, 34, 10, 92, 9, 3.6)
    at(padlock, 64, 66, 0.56)


# Regulated Foreign Investment
def law_regulated_foreign_investment():
    at(briefcase, 52, 74, 0.86)
    at(doc, 88, 56, 0.72, 8, 5, True)


# FDI Encouraged
@frame(1, 64, 60)
def law_fdi_encouraged():
    at(coin, 64, 40, 0.64)
    at(handshake, 64, 84, 1.0)


# Foreign Concessions
@frame(0.94, 62, 66)
def law_foreign_concessions():
    at(derrick, 44, 66, 1.02)
    at(flag, 88, 58, 0.62)
    with place(92, 112):
        stack(3, 18, 6)
