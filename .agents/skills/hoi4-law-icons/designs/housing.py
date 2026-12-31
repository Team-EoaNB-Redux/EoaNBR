"""Designs for housing. Shared motifs live in scripts/motifs.py."""

from bronze import P
from motifs import at, box, crane, flag, flats, frame, hand_out, heart, house, prohibit


# No Public Housing
@frame(0.98, 64, 64)
def law_no_public_housing():
    at(flats, 64, 64, 0.72)
    at(prohibit, 64, 64)


# Housing Assistance
@frame(0.90, 63, 69)
def law_housing_assistance():
    at(house, 74, 46, 0.82)
    at(hand_out, 62, 96, 1.0)


# Housing Projects
@frame(0.97, 60, 60)
def law_housing_projects():
    at(crane, 56, 58, 1.0)
    at(flats, 60, 82, 0.6)
    at(flats, 94, 82, 0.6)


# Social Housing
def law_social_housing():
    # terrace of equal homes
    for x in (30, 64, 98):
        P(box(x - 17, 62, x + 17, 110), 160, 1.7, 0.95, shadow=1.3)
        P([x - 20, 64, x, 40, x + 20, 64], 188, 1.7, 0.95, shadow=1.2)
        P(box(x + 5, 86, x + 13, 110), 66, 1, 0.45)
        P(box(x - 12, 84, x - 2, 96), 72, 0.8, 0.45)
        P(box(x - 6, 68, x + 6, 78), 72, 0.8, 0.45)
    at(heart, 64, 26, 0.34)
    P(box(10, 109, 118, 115), 180, 1.1, 0.8)


# State Housing
@frame(0.95, 64, 59)
def law_state_housing():
    at(flats, 32, 74, 0.72)
    at(flats, 96, 74, 0.72)
    at(flats, 64, 68, 0.88)
    at(flag, 74, 24, 0.32)
