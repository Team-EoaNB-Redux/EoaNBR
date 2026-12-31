"""Designs for army_model. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, bead, mark, place
from motifs import (
    at,
    bag,
    box,
    bust,
    caps,
    coronet,
    frame,
    helmet,
    kepi,
    pitchfork,
    rbox,
    rifle,
    sabre,
    shield,
    spear,
    sword,
)


def broad_spear(t=196):
    """Broad-bladed spear, point up, -62 to 60."""
    P(caps(0, -24, 0, 57, 3), 138, 1.2, 0.8)
    P("M 0 -62 C 13 -46 11 -34 4 -24 L -4 -24 C -11 -34 -13 -46 0 -62 Z", t, 1.4, 0.9, shadow=1.2)
    mark("M 0 -59 C 11 -45 10 -34 4 -25 L 0 -25 Z", t - 62)
    P(box(-4.6, -25, 4.6, -15), 172, 1.1, 0.6, shade=lambda x, y: 26 * np.sin(y * 1.9))


def hide_shield():
    """Tall hide shield laced to its centre stick."""
    s = "M 0 -50 C 20 -38 31 -20 31 0 C 31 20 20 38 0 50 C -20 38 -31 20 -31 0 C -31 -20 -20 -38 0 -50 Z"
    P(s, 172, 2, 1, shadow=1.8, shade=lambda x, y: 24 * np.cos(x * 0.1 + 0.7))
    with place(0, 0, 0, 0.87, 0.9):
        face = P(s, 142, 1.3, 0.5, metal=0.6, shade=lambda x, y: 30 * np.cos(x * 0.09 + 0.75))
    mark("M -40 -24 C -24 -34 -15 -28 -15 -19 C -15 -10 -22 -12 -23 -4 C -24 3 -32 4 -40 0 Z", 96, face)
    mark("M 40 0 C 26 -6 20 2 21 9 C 22 15 14 15 14 22 C 14 32 26 34 40 26 Z", 96, face)
    for y in (-30, -18, -6, 6, 18, 30):
        P(rbox(-8.5, y - 2.6, 8.5, y + 2.6, 1.6), 196, 0.9, 0.5)
    P(caps(0, -58, 0, 58, 2.7), 150, 1.2, 0.8)


# Tribal Levies
@frame(0.96, 64, 65.5)
def law_tribal_levies():
    at(broad_spear, 64, 64, 1.04, 43)
    at(broad_spear, 64, 64, 1.04, -43, flip=True)
    at(hide_shield, 64, 65, 0.97)


# Feudal Levies
@frame(1.10, 69, 60)
def law_feudal_levies():
    at(pitchfork, 64, 64, 1.02, 42)
    at(spear, 64, 64, 0.98, -42)
    at(shield, 64, 66, 0.72, 0, coronet, 0.55)


# National Militia
@frame(0.96, 64, 65)
def law_national_militia():
    for x, r in ((30, -12), (64, 0), (98, 12)):
        at(rifle, x, 52, 0.76, r)
    for x in (34, 94):
        at(bust, x, 80, 0.72, 0, "cap")
    at(bust, 64, 84, 0.86, 0, "bowler")


# Professional Army
@frame(1.10, 64, 69)
def law_professional_army():
    at(rifle, 64, 66, 1.02, 47)
    at(rifle, 64, 66, 1.02, -47, flip=True)
    at(kepi, 64, 60, 0.82)


# Private Military
@frame(1, 64, 71)
def law_private_military():
    at(sabre, 64, 62, 1.02, 46)
    at(sabre, 64, 62, 1.02, -46, flip=True)
    at(bag, 64, 74, 0.72)


# Abolished Army
@frame(1.14, 73, 64)
def law_abolished_army():
    # snapped sword over an empty helmet
    with place(42, 48, -28):
        P("M -7 34 L -7 -8 L -2 -16 L 1 -6 L 7 -18 L 7 34 Z", 196, 1.2, 0.95)
        P(rbox(-24, 32, 24, 40, 3), 172, 1.6, 0.85)
        P(box(-4.5, 40, 4.5, 60), 118, 1.3, 0.8)
        bead(0, 64, 7)
    with place(88, 34, 58):
        P("M -7 24 L -7 -12 L 0 -30 L 7 -12 L 7 16 L 2 24 L -2 14 Z", 200, 1.2, 0.95)
        mark([0, -28, 6, -12, 6, 14, 0, 16], 136)
    at(helmet, 82, 92, 0.72, 172)
