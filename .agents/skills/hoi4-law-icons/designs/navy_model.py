"""Designs for navy_model. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, line, oval, place
from motifs import (
    anchor,
    at,
    barrel,
    battleship,
    cannon,
    frame,
    globe,
    prohibit,
    rbox,
    sailship,
    steamer,
    torpedo,
    tower,
    waves,
    windows,
)


# Diplomatic Fleet
def law_diplomatic_fleet():
    at(globe, 64, 50, 0.86)
    at(battleship, 64, 84, 0.98)


# Merchant Fleet
@frame(0.94, 64, 62)
def law_merchant_fleet():
    at(sailship, 60, 58, 0.98)
    at(waves, 64, 102, 1.0)
    at(barrel, 94, 84, 0.48)


# Raiding Fleet
@frame(0.91, 69, 65)
def law_raiding_fleet():
    with place(74, 50, -24):
        steamer(150, False)
    P("M 10 76 L 118 76 L 118 80 L 10 80 Z", 120, 0.8, 0.6)
    at(waves, 64, 82, 1.04)
    at(torpedo, 48, 106, 0.72, -12)


# Capital Fleet
@frame(0.93, 64, 66)
def law_capital_fleet():
    # dreadnought bow on
    P("M 34 60 L 94 60 L 78 112 L 50 112 Z", 138, 2, 1, shade=lambda x, y: 44 * np.cos((x - 60) * 0.075) - 34 * (x > 64), shadow=1.5)
    line("M 64 60 L 64 112", 2.4, 215, b=0.6, edge=0.2)
    line("M 33 60 L 95 60", 5, 205, b=1.3, edge=0.6)
    P([46, 60, 50, 40, 78, 40, 82, 60], 168, 1.6, 0.9)
    P([54, 40, 56, 26, 72, 26, 74, 40], 180, 1.4, 0.8)
    windows(57, 30, 3, 1, 5.4, 1, 3.4, 4)
    line("M 64 26 L 64 9 M 54 16 L 74 16", 2.8, 175, b=0.7, edge=0.7)
    for x in (54, 64, 74):
        P(oval(x, 52, 4.6), 195, 1.4, 0.7)
        P(oval(x, 52, 2.4), 35, 0.5, 0.2)
    for s in (-1, 1):
        at(anchor, 64 + s * 14, 78, 0.18)
        with place(64, 60, 0, s, 1):
            line("M 34 -2 L 54 -10 M 34 4 L 55 -3", 4, 180, b=1.1, edge=0.7)
            P(rbox(27, -8, 40, 8, 3), 160, 1.5, 0.8)
    at(waves, 64, 108, 0.94)


# Coastal Defense
@frame(0.95, 68, 67)
def law_coastal_defense():
    at(tower, 40, 58, 0.82)
    at(cannon, 82, 72, 0.74)
    P("M 12 92 L 116 92 L 110 102 L 16 102 Z", 130, 1.5, 0.9)
    at(waves, 64, 107, 0.98, 0, 1)


# No Permanent Navy
@frame(0.98, 64, 64)
def law_no_permanent_navy():
    at(anchor, 64, 64, 0.8)
    at(prohibit, 64, 64)
