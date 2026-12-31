"""Designs for corporate_affairs. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, place
from motifs import (
    arc,
    at,
    barrel,
    basket,
    bust,
    crown,
    cyl,
    factory,
    flag,
    frame,
    octopus,
    padlock,
    prohibit,
    puffs,
    rbox,
    shield,
    starm,
)


# Royal Monopolies
@frame(0.97, 64, 62)
def law_royal_monopolies():
    at(crown, 64, 38, 0.62)
    at(barrel, 36, 88, 0.6)
    at(barrel, 92, 88, 0.6)
    at(barrel, 64, 88, 0.64)


# Industry Titans
@frame(0.83, 69, 63)
def law_industry_titans():
    at(factory, 64, 82, 0.98, 0, 0)
    for x in (28, 100):
        at(stack_chimney, x, 56)
    at(bust, 64, 66, 1.02, 0, "top")


def stack_chimney():
    with place(1, -26, 0, 0.55):
        puffs()
    P([-6, -26, 6, -26, 8, 50, -8, 50], 162, 1.6, 0.95, shade=cyl(0, 7))
    P(rbox(-8, -30, 8, -23, 2), 190, 1.1, 0.6)


# Non-Interference
@frame(1, 59, 64)
def law_non_interference():
    at(factory, 54, 56, 0.86)
    at(padlock, 88, 88, 0.62, 0, True)


# Anti-Trust Regulation
@frame(0.98, 64, 64)
def law_anti_trust_regulation():
    at(octopus, 64, 64, 0.84)
    at(prohibit, 64, 64)


# Consumer Protection
@frame(0.93, 64, 67)
def law_consumer_protection():
    at(shield, 64, 64, 1.12, 0, basket, 0.56)


# Stakeholder Corporations
@frame(0.89, 64, 60)
def law_stakeholder_corporations():
    at(factory, 64, 60, 0.5)
    for x, y, k in ((64, 28, "top"), (24, 62, "worker"), (104, 62, "woman"), (64, 102, "cap")):
        at(bust, x, y, 0.42, 0, k)
    for a in (-62, 28, 118, 208):
        line(arc(64, 64, 44, a, a + 34), 4, 170, b=1.1, edge=0.7)


# State Enterprises Only
@frame(0.96, 64, 64)
def law_state_enterprises_only():
    at(factory, 58, 74, 0.94)
    at(flag, 88, 44, 0.66, 0, 178, starm)
