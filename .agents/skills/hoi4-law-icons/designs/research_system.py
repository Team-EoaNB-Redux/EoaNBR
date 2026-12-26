"""Designs for research_system. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    at,
    books,
    box,
    bust,
    candle,
    coin,
    dividers,
    flag,
    flask,
    frame,
    gear,
    microscope,
    owl,
    rbox,
    starm,
    target,
    telescope,
)


# Uninstitutionalized
def law_uninstitutionalized():
    at(candle, 44, 64, 1.0)
    at(gear, 90, 50, 0.54)
    at(dividers, 92, 88, 0.52)


# Independent Scholarship
@frame(1, 68, 69)
def law_independent_scholarship():
    at(telescope, 64, 62, 1.06)


# Academic Societies
@frame(0.94, 65, 68)
def law_academic_societies():
    at(owl, 64, 52, 0.86)
    at(books, 64, 86, 0.86, 0, 2)


# Corporate Laboratories
def law_corporate_laboratories():
    at(flask, 50, 62, 1.0)
    at(coin, 90, 86, 0.58)


# Research Councils
@frame(0.98, 64, 63)
def law_research_councils():
    for x in (30, 98):
        at(bust, x, 52, 0.6)
    at(flask, 64, 46, 0.68)
    P(rbox(10, 76, 118, 86, 3), 188, 1.7, 0.95, shadow=1.3)
    P(box(18, 86, 110, 114), 142, 1.7, 0.95)
    at(coin, 64, 100, 0.24)


# Mission-Oriented Research
@frame(0.97, 66, 62)
def law_mission_oriented_research():
    at(target, 56, 72, 0.96)
    with place(80, 48, 45):
        P(box(-2.6, -34, 2.6, 34), 150, 1.2, 0.9)
        P([-2, -26, -11, -34, -11, -46, -2, -38], 195, 1.1, 0.7)
        P([2, -26, 11, -34, 11, -46, 2, -38], 170, 1.1, 0.7)


# State Research Institutes
@frame(1, 69, 63)
def law_state_research_institutes():
    at(microscope, 52, 66, 0.98)
    at(flag, 92, 42, 0.62, 0, 178, starm)
