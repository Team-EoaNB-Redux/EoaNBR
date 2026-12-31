"""Designs for trade. Shared motifs live in scripts/motifs.py."""

from bronze import place
from motifs import (
    arrow,
    at,
    crate,
    cycle,
    factory,
    frame,
    globe,
    padlock,
    sailship,
    stack,
    temple,
    wall,
)


# Autarky
@frame(0.98, 64, 60)
def law_autarky():
    at(cycle, 64, 64, 1.08, 0, 1, 42, 9, 175, 26, -60)
    at(factory, 64, 68, 0.54)


# State-Controlled Trade
@frame(0.98, 64, 59)
def law_state_controlled_trade():
    at(temple, 64, 48, 0.94)
    for x in (36, 64, 92):
        at(crate, x, 100, 0.32)


# Mercantilism
@frame(0.94, 67, 62)
def law_mercantilism():
    at(sailship, 64, 56, 0.94)
    for x, n in ((34, 2), (64, 3), (94, 2)):
        with place(x, 118 - 4):
            stack(n, 14, 5)


# Protectionism
@frame(0.90, 64, 60)
def law_protectionism():
    at(factory, 64, 46, 0.86)
    at(wall, 64, 92, 0.98)


# Strategic Controls
@frame(1.12, 64, 62)
def law_strategic_controls():
    at(crate, 64, 62, 1.12, 0, None)
    at(padlock, 64, 70, 0.62)


# Free Trade
@frame(0.94, 64, 64)
def law_free_trade():
    at(globe, 64, 64, 0.72)
    at(arrow, 68, 24, 0.84)
    at(arrow, 60, 104, 0.84, 180)


# Export-Oriented
def law_export_oriented():
    at(crate, 46, 74, 0.86)
    at(arrow, 78, 48, 0.94, -38, 200, 11, 24)
