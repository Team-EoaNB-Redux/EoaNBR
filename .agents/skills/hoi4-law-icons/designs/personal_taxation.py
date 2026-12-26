"""Designs for personal_taxation. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import at, bag, box, bust, coin, crown, fist, frame, percent, prohibit, stack


# No Personal Taxation
@frame(0.98, 64, 64)
def law_no_personal_taxation():
    at(coin, 64, 64, 0.84)
    at(prohibit, 64, 64)


# Poll Taxation
@frame(0.97, 64, 69)
def law_poll_taxation():
    at(bust, 48, 66, 1.14)
    at(coin, 90, 82, 0.6)


# Class-Based Taxation
@frame(1, 64, 73)
def law_class_based():
    P(box(12, 100, 44, 116), 140, 1.6, 0.9)
    P(box(48, 90, 80, 116), 155, 1.6, 0.9)
    P(box(84, 78, 116, 116), 170, 1.6, 0.9)
    at(bust, 28, 78, 0.5, 0, "cap")
    at(bust, 64, 68, 0.5, 0, "top")
    at(bust, 100, 56, 0.5, 0, "crown")


# Proportional Taxation
def law_proportional():
    at(coin, 64, 64, 1.12, 0, percent, 168, 1.0)


# Graduated Taxation
@frame(1, 65, 72)
def law_graduated():
    for x, n in ((26, 2), (52, 5), (78, 8), (104, 11)):
        with place(x, 112):
            stack(n, 12, 6)


# Profit Expropriation
@frame(0.97, 64, 65)
def law_profit_expropriation():
    at(bag, 64, 84, 0.72)
    at(fist, 64, 54, 0.84, 180)
