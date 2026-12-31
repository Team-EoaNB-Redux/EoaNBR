"""Designs for slavery. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    at,
    caps,
    chain,
    fist,
    frame,
    globe,
    hourglass,
    padlock,
    rbox,
    sailship,
    scroll,
    shackles,
)


# Slave Trade
@frame(0.91, 68, 61)
def law_slave_trade():
    at(sailship, 64, 48, 0.86)
    at(shackles, 64, 98, 0.62)


# Colonial Slavery
def law_colonial_slavery():
    at(globe, 64, 60, 0.94)
    chain(14, 48, 114, 80, 8, 4)
    at(padlock, 78, 92, 0.44)


# Legacy Slavery
def law_legacy_slavery():
    at(scroll, 64, 54, 0.88)
    at(shackles, 64, 90, 0.86)


# Gradual Emancipation
@frame(0.95, 64, 66)
def law_gradual_emancipation():
    at(hourglass, 64, 46, 0.72)
    at(shackles, 64, 96, 0.76)


# Slavery Banned
@frame(1, 64, 67)
def law_slavery_banned():
    at(fist, 38, 80, 0.7, -14)
    at(fist, 90, 80, 0.7, 14)
    for s, x in ((-1, 35), (1, 93)):
        P(rbox(x - 17, 89, x + 17, 101, 4), 190, 1.9, 0.95, bulge=12)
    chain(38, 48, 48, 26, 2, 4.4)
    chain(90, 48, 80, 26, 2, 4.4)
    for r in (-50, 0, 50):
        with place(64, 34, r):
            P(caps(0, -8, 0, -18, 2), 220, 0.8, 0.6)
