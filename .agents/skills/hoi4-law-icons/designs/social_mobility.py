"""Designs for social_mobility. Shared motifs live in scripts/motifs.py."""

from bronze import P, bead, line
from motifs import (
    at,
    ball_chain,
    box,
    caps,
    coronet,
    figure,
    frame,
    ladder,
    laurel,
    pitchfork,
    shield,
    starm,
    sword,
    tophat,
)


# Caste System
@frame(0.96, 64, 64)
def law_caste_system():
    # stacked, sealed tiers
    for y0, y1, a, b, t in ((16, 38, 3, 15, 205), (43, 62, 18, 28, 178), (67, 86, 31, 41, 152), (91, 112, 44, 55, 128)):
        P([64 - a, y0, 64 + a, y0, 64 + b, y1, 64 - b, y1], t, 2.2, 1, shadow=1.4)


# Serfdom
@frame(0.86, 64, 64)
def law_serfdom():
    at(pitchfork, 82, 58, 1.0, 26)
    at(ball_chain, 54, 82, 0.92)


# Estate Society
@frame(1, 64, 60)
def law_estate_society():
    for r, f in ((-40, crozier), (40, pitchfork), (0, sword)):
        at(f, 64, 62, 1.0, r)
    at(shield, 64, 74, 0.6, 0, coronet, 0.55)


def crozier():
    P(caps(0, -20, 0, 54, 3), 160, 1.3, 0.9)
    line("M 0 -18 C 0 -34 -18 -34 -18 -44 C -18 -58 8 -60 10 -46 C 10 -36 -6 -36 -5 -45", 5, 190, b=1.4, edge=0.85, bulge=12)
    bead(0, -18, 5)


# Stratified Society
@frame(0.93, 69, 61)
def law_stratified_society():
    P([12, 114, 12, 98, 38, 98, 38, 82, 64, 82, 64, 66, 90, 66, 90, 50, 116, 50, 116, 114], 140, 1.8, 0.95, shadow=1.4)
    for x, y in ((12, 98), (38, 82), (64, 66), (90, 50)):
        P(box(x, y - 2, x + 27, y + 3), 200, 1, 0.5)
    at(tophat, 100, 32, 0.62)
    at(figure, 26, 66, 0.6, 0, "worker")


# Meritocracy
@frame(0.88, 64, 65)
def law_meritocracy():
    at(ladder, 64, 78, 0.74)
    at(laurel, 64, 62, 1.06)
    at(starm, 64, 32, 0.46)


# Affirmative Action
@frame(1, 62, 72)
def law_affirmative_action():
    # boxes lift shorter figures to the same height
    for x, s, h in ((28, 0.86, 0), (64, 0.68, 18), (100, 0.5, 36)):
        if h:
            P(box(x - 15, 114 - h, x + 15, 114), 150, 1.7, 0.95)
            for y in range(18, h + 1, 18):
                P(box(x - 15, 114 - y, x + 15, 118 - y), 200, 0.9, 0.4)
        at(figure, x, 114 - h - 51 * s, s, 0, "man", 168)
