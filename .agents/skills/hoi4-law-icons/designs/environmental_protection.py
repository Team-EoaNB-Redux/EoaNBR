"""Designs for environmental_protection. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, line, oval, place
from motifs import (
    arrow,
    at,
    axe,
    cycle,
    cyl,
    drop,
    factory,
    frame,
    laurel,
    leaf,
    pine,
    pipe_valve,
    prohibit,
    puffs,
    rbox,
    shield,
    stag,
)


# No Environmental Laws
@frame(1, 75, 63)
def law_no_environmental_laws():
    with place(52, 86):
        P("M -30 26 Q -22 14 -24 -10 L 26 -10 Q 26 14 36 26 L 18 22 L 6 28 L -8 22 Z", 128, 1.9, 1, shade=lambda x, y: 20 * np.sin(x * 0.7))
        P(oval(1, -10, 25, 8), 200, 1.5, 0.7)
        for r in (17, 10, 4):
            line(oval(1, -10, r, r * 0.32), 1.3, 110, b=0.3, edge=0.1, shadow=0.1)
    at(axe, 78, 48, 0.84, 34)


# Forest Protection
@frame(0.93, 64, 61)
def law_forest_protection():
    at(pine, 34, 62, 0.86)
    at(pine, 94, 62, 0.86)
    at(pine, 64, 54, 0.94)
    at(shield, 64, 92, 0.44, 0, leaf, 0.62)


# Nature Conservation
@frame(0.87, 64, 71)
def law_nature_conservation():
    at(laurel, 64, 66, 1.08)
    at(stag, 64, 64, 0.8)


# Pollution Controls
@frame(1, 55, 65)
def law_pollution_controls():
    at(pipe_valve, 60, 58, 0.98)
    at(drop, 86, 98, 0.36)


# Emission Controls
@frame(0.91, 65, 55)
def law_emission_controls():
    for x, y in ((34, 60), (60, 70)):
        with place(x, y):
            P([-8, -14, 8, -14, 11, 50 - (y - 60), -11, 50 - (y - 60)], 165, 1.7, 0.95, shade=cyl(0, 9))
            P(rbox(-11, -20, 11, -11, 2), 195, 1.2, 0.7)
    with place(38, 38, 0, 1.0):
        puffs()
    P(rbox(12, 106, 76, 114, 2), 180, 1.3, 0.8)
    at(arrow, 98, 74, 0.72, 90, 190, 12, 27)


# Net Zero
@frame(0.92, 64, 64)
def law_net_zero():
    at(cycle, 64, 64, 1.12, 0, 2)
    at(leaf, 64, 64, 0.58, 18)


# Industry Bans
@frame(0.98, 64, 64)
def law_industry_bans():
    at(factory, 64, 66, 0.76)
    at(prohibit, 64, 64)
