"""Designs for financial_system. Shared motifs live in scripts/motifs.py."""

from bronze import line, place
from motifs import (
    at,
    barchart,
    coin,
    crown,
    flag,
    frame,
    laurel,
    note,
    pound,
    prohibit,
    safe,
    starm,
    strings,
    temple,
    trend,
)


# No Banking System
@frame(0.98, 64, 64)
def law_no_banking_system():
    at(temple, 64, 66, 0.76, 0, pound)
    at(prohibit, 64, 64)


# Commercial Banking
@frame(0.97, 64, 62)
def law_commercial_banking():
    at(temple, 64, 54, 1.02)
    at(coin, 64, 92, 0.52)


# Free Banking
@frame(1, 67, 67)
def law_free_banking():
    for r, x, em in ((26, 78, starm), (2, 66, crown), (-22, 54, pound)):
        with place(x, 67, r - 90, 0.9):
            note(lambda: at(em, 0, 0, 0.9, 90))


# Capital Markets
@frame(0.97, 63, 63)
def law_capital_markets():
    at(barchart, 64, 72, 0.98, 0, (20, 34, 28, 52, 64), 130)
    at(trend, 60, 46, 0.94)


# Independent Central Bank
@frame(0.87, 64, 69)
def law_independent_central_bank():
    at(laurel, 64, 64, 1.08)
    at(temple, 64, 62, 0.66, 0, pound)


# Central Bank Interference
@frame(0.87, 64, 59)
def law_central_bank_interference():
    line("M 28 40 L 26 76 M 100 40 L 102 76 M 64 40 L 64 60", 1.8, 185, b=0.4, edge=0.5)
    at(temple, 64, 88, 0.76, 0, pound)
    at(strings, 64, 46, 1.0)


# Bank Nationalization
@frame(1, 73, 61)
def law_bank_nationalization():
    at(safe, 60, 70, 0.88)
    at(flag, 92, 48, 0.72, 0, 178, starm)
