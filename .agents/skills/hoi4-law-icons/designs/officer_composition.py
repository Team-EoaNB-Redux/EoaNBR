"""Designs for officer_composition. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, oval, place
from motifs import (
    at,
    ballot_box,
    book_open,
    bust,
    caps,
    crown,
    epaulette,
    flag,
    frame,
    peaked,
    stack,
    starm,
    sword,
)


# Military Caste
@frame(1.18, 64, 63)
def law_military_caste():
    at(sword, 64, 60, 1.0, 45)
    at(sword, 64, 60, 1.0, -45)
    at(crown, 64, 74, 0.66)


# Aristocratic Officers
@frame(0.97, 64, 63)
def law_aristocratic_officers():
    at(bust, 64, 70, 1.14, 0, "crown", 165)
    for s in (-1, 1):
        for j in range(4):
            P(caps(64 + s * (25 + j * 5), 92, 64 + s * (26 + j * 5.4), 104, 2.2), 185, 0.9, 0.6)
        P(oval(64 + 32 * s, 89, 12, 5.6), 208, 1.5, 0.7)
    line("M 40 86 L 82 116", 7, 205, b=1.5, edge=0.6)
    at(starm, 82, 101, 0.16, 0, 225)


# Purchased Commissions
@frame(0.97, 61, 66)
def law_purchased_commissions():
    at(epaulette, 44, 62, 1.04)
    with place(90, 104):
        stack(6, 23, 8)


# Professional Officers
@frame(0.95, 64, 65)
def law_professional_officers():
    at(book_open, 64, 86, 0.98)
    at(peaked, 64, 42, 0.86)


# Politicized Officers
@frame(1, 69, 61)
def law_politicized_officers():
    at(flag, 74, 58, 0.98, 0, 165, starm)
    at(bust, 48, 76, 0.92, 0, "officer")


# Elected Officers
def law_elected_officers():
    at(ballot_box, 64, 74, 0.86, 0, starm, 0.4, False)
    at(peaked, 64, 38, 0.76)
