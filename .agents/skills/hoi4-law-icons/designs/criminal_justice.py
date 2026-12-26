"""Designs for criminal_justice. Shared motifs live in scripts/motifs.py."""

from bronze import P, line
from motifs import (
    at,
    bag,
    ball_chain,
    bars,
    book_open,
    box,
    bust,
    frame,
    gallows,
    pickaxe,
    scales,
    sprout,
    starm,
)


# Arbitrary Justice
@frame(0.94, 64, 60)
def law_arbitrary_justice():
    at(scales, 64, 64, 1.12, 0, 26, lambda: starm(180), bag, 0.34)


# Political Incarceration
def law_political_incarceration():
    P(box(28, 26, 100, 102), 40, 1, 0.4)
    at(bust, 64, 66, 0.84, 0, "", 205, 190)
    at(bars, 64, 64, 1.06, 0, 3, True, 128, (28,))


# Penal Labor
@frame(0.97, 57, 65)
def law_penal_labor():
    at(pickaxe, 56, 56, 0.96, -22)
    at(ball_chain, 72, 82, 0.78)


# Severe Punishments
def law_severe_punishments():
    at(gallows, 64, 64, 1.0)


# Penitentiary System
@frame(0.95, 64, 70)
def law_penitentiary_system():
    # cell-block gate
    P("M 12 114 L 12 34 L 26 34 L 26 22 L 38 22 L 38 34 L 50 34 L 50 22 L 78 22 L 78 34 L 90 34 L 90 22 L 102 22 L 102 34 L 116 34 L 116 114 Z", 148, 2, 1, shadow=1.5)
    for x in (22, 98):
        for y in (48, 72):
            P(box(x - 4, y, x + 12, y + 14), 55, 0.9, 0.45)
            line(f"M {x + 1} {y} L {x + 1} {y + 14} M {x + 7} {y} L {x + 7} {y + 14}", 2, 180, b=0.5, edge=0.3)
    P("M 42 114 L 42 68 Q 64 40 86 68 L 86 114 Z", 45, 1.2, 0.5)
    for x in (48, 56, 64, 72, 80):
        y = 54 + abs(x - 64) * 0.55
        P(box(x - 2, y, x + 2, 114), 180, 1, 0.5)
    P(box(43, 80, 85, 84), 180, 0.9, 0.5)
    P(box(43, 100, 85, 104), 180, 0.9, 0.5)
    P(box(8, 112, 120, 118), 185, 1.1, 0.8)


# Penal Correction
@frame(0.91, 64, 67)
def law_penal_correction():
    at(bars, 64, 46, 0.78)
    at(book_open, 64, 92, 0.94)


# Criminal Rehabilitation
@frame(0.96, 64, 65)
def law_criminal_rehabilitation():
    at(bars, 64, 50, 0.84)
    at(sprout, 64, 80, 0.8, 0, 200)
    at(oval_soil, 64, 116)


def oval_soil():
    P("M -40 4 Q 0 -20 40 4 Z", 118, 1.7, 0.95)
