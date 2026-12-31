"""Designs for taxation_level. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, line, place
from motifs import at, bag, box, caps, cyl, doc, frame, hand_out, rbox, stack


# Minimal Taxation
@frame(1, 64, 91)
def law_minimal_taxation():
    at(hand_out, 64, 86, 1.0)
    with place(74, 76):
        stack(1, 18, 6)


# Low Taxation
@frame(1, 64, 82)
def law_low_taxation():
    at(hand_out, 64, 90, 1.0)
    with place(76, 80):
        stack(4, 19, 7)


# Moderate Taxation
def law_moderate_taxation():
    at(doc, 48, 58, 0.96, -4, 5, True)
    with place(90, 112):
        stack(6, 21, 7)


# High Taxation
@frame(0.95, 64, 66)
def law_high_taxation():
    at(bag, 50, 56, 0.94)
    with place(28, 114):
        stack(3, 18, 6)
    with place(64, 116):
        stack(2, 18, 6)
    with place(98, 114):
        stack(9, 19, 7)


# Extreme Taxation
@frame(0.98, 64, 64)
def law_extreme_taxation():
    # screw press crushing a stack of coins
    P(rbox(14, 104, 114, 118, 3), 140, 1.8, 0.95)
    for x in (22, 106):
        P(box(x - 6, 20, x + 6, 106), 158, 1.7, 0.95, shade=cyl(x, 6))
    P(rbox(12, 24, 116, 38, 4), 170, 1.9, 0.95, shadow=1.3)
    P(box(57, 14, 71, 66), 180, 1.4, 0.9, shade=lambda x, y: 34 * np.sin(y * 1.25 + x * 0.2))
    P(caps(38, 14, 90, 14, 4.4), 190, 1.6, 0.9)
    P(rbox(34, 62, 94, 74, 3), 172, 1.8, 0.95, shadow=1.3)
    with place(64, 100):
        stack(3, 25, 5)
    for s in (-1, 1):
        line(f"M {64 + 30 * s} 82 L {64 + 36 * s} 78 M {64 + 30 * s} 92 L {64 + 37 * s} 94", 2.6, 215, b=0.6, edge=0.5)
