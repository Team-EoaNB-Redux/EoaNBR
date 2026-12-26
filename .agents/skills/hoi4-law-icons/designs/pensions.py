"""Designs for pensions. Shared motifs live in scripts/motifs.py."""

from bronze import place
from motifs import at, bust, cane, chair, coin, frame, medal, prohibit, purse, stack, wheelchair


# No Pensions
@frame(0.98, 64, 64)
def law_no_pensions():
    at(cane, 44, 66, 0.68)
    at(purse, 76, 72, 0.56)
    at(prohibit, 64, 64)


# Military Pensions
@frame(1, 68, 63)
def law_military_pensions():
    at(medal, 48, 60, 1.02)
    with place(92, 110):
        stack(6, 20, 7)


# Public Servant Pensions
def law_public_servant_pensions():
    at(bust, 48, 66, 1.08, 0, "bowler")
    with place(94, 112):
        stack(6, 19, 7)


# Old Age Pensions
@frame(1, 62, 61)
def law_old_age_pensions():
    at(chair, 58, 62, 0.96)
    at(coin, 96, 90, 0.4)


# Disability Pensions
@frame(1, 69, 65)
def law_disability_pensions():
    at(wheelchair, 56, 60, 0.98)
    with place(100, 114):
        stack(4, 15, 6)
