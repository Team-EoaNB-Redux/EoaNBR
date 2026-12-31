"""Designs for economic_system. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, oval, place
from motifs import (
    at,
    coin,
    derrick,
    frame,
    gear,
    hammer,
    helm,
    house,
    hut,
    key,
    minecart,
    plough,
    pound,
    scales,
    stack,
    stall,
    starm,
    wheat,
)


# Customary Economy
@frame(1, 61, 62)
def law_customary_economy():
    at(hut, 50, 54, 0.9)
    with place(92, 86, 0, 0.62):
        P("M -14 -44 L 14 -44 L 12 -30 C 46 -14 40 34 18 46 L -18 46 C -40 34 -46 -14 -12 -30 Z", 150, 2.4, 1, bulge=16, shadow=1.5)
        P(oval(0, -44, 18, 5.5), 195, 1.3, 0.7)
        P(oval(0, -44, 12, 3), 50, 0.7, 0.2)
        line("M -34 -6 L -20 4 L -8 -6 L 4 4 L 16 -6 L 34 5", 3.4, 90, b=0.7, edge=0.1, shadow=0.1)


# Agrarian Economy
@frame(0.84, 65, 69)
def law_agrarian_economy():
    for x, r in ((28, -10), (52, -3), (76, 3), (100, 10)):
        at(wheat, x, 44, 0.6, r)
    at(plough, 64, 86, 1.06)


# Extraction Economy
@frame(0.95, 64, 67)
def law_extraction_economy():
    at(derrick, 84, 56, 0.9)
    at(minecart, 50, 86, 0.76)


# Rentier Economy
@frame(1, 64, 67)
def law_rentier_economy():
    at(key, 38, 62, 0.98, -16)
    at(house, 82, 50, 0.68)
    with place(74, 114):
        stack(3, 17, 6)
    with place(102, 114):
        stack(2, 14, 6)


# Free Market Capitalism
@frame(1.09, 64, 61)
def law_free_market_capitalism():
    at(stall, 64, 62, 1.0)
    at(coin, 64, 82, 0.42)


# State-Guided Capitalism
@frame(0.96, 64, 64)
def law_state_guided_capitalism():
    at(helm, 64, 64, 1.08, 0, 165, pound)


# Market Socialism
@frame(0.88, 64, 66)
def law_market_socialism():
    at(scales, 64, 64, 1.12, 0, 0, lambda: gear(46, 8, 15), coin, 0.32)


# Command Economy
def law_command_economy():
    at(gear, 64, 64, 1.16, 0, 46, 12, 0)
    at(oval_plate, 64, 64)
    at(hammer, 64, 66, 0.62, -42)
    at(starm, 64, 64, 0.5, 0, 215)


def oval_plate():
    P(oval(0, 0, 33), 98, 1.3, 0.5)
