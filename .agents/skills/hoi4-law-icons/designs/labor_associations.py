"""Designs for labor_associations. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, place
from motifs import (
    at,
    box,
    bust,
    dividers,
    fist,
    frame,
    gear,
    hammer,
    handshake,
    placard,
    prohibit,
    rbox,
    shield,
    temple,
    wrench,
)


# Guild System
@frame(0.96, 64, 71)
def law_guild_system():
    # hanging trade sign
    line("M 18 114 L 18 16", 6, 140, b=1.7, edge=0.95)
    line("M 16 24 L 114 24", 5, 160, b=1.4, edge=0.9)
    line("M 20 48 Q 24 28 44 25", 3.6, 170, b=1, edge=0.7)
    line("M 46 26 L 46 40 M 92 26 L 92 40", 2.6, 185, b=0.6, edge=0.6)
    with place(69, 76, 0, 0.94):
        shield(None, 0.6, 118)
    at(hammer, 69, 74, 0.52, -40)
    at(dividers, 69, 74, 0.52, 28)


# Combination Acts
@frame(0.98, 64, 64)
def law_combination_acts():
    at(handshake, 64, 62, 0.8)
    at(prohibit, 64, 64)


# Anti-Strike Laws
@frame(0.98, 64, 64)
def law_anti_strike_laws():
    at(placard, 64, 66, 0.84, 0, fist, 0.5)
    at(prohibit, 64, 64)


# Right to Associate
def law_right_to_associate():
    at(gear, 64, 64, 1.18, 0, 46, 12, 34, 142, False)
    at(handshake, 64, 66, 0.74)


# Union Protections
@frame(0.93, 64, 67)
def law_union_protections():
    at(shield, 64, 64, 1.12, 0, fist, 0.62)


# Corporatized Unions
@frame(1, 62, 59)
def law_corporatized_unions():
    at(hammer, 64, 82, 0.76, -46)
    at(wrench, 64, 82, 0.76, 46)
    at(temple, 64, 42, 0.8)


# Factory Councils
@frame(0.98, 64, 65)
def law_factory_councils():
    for x in (32, 96):
        at(bust, x, 52, 0.66, 0, "worker")
    at(bust, 64, 48, 0.72, 0, "worker")
    P(rbox(10, 74, 118, 84, 3), 185, 1.7, 0.95, shadow=1.3)
    P(box(18, 84, 110, 114), 142, 1.7, 0.95)
    at(gear, 64, 98, 0.34)
