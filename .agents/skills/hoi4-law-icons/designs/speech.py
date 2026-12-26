"""Designs for speech. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    at,
    box,
    bubble,
    bust,
    flag,
    frame,
    megaphone,
    newspaper,
    placard,
    prohibit,
    scissors,
    shield,
)


# Socially Regulated
@frame(0.88, 64, 63)
def law_socially_regulated():
    for x, k in ((26, "cap"), (102, "woman"), (64, "old")):
        at(bust, x, 88, 0.66, 0, "bowler" if k == "old" else k)
    with place(64, 32, 0, 0.62):
        bubble()


# Outlawed Dissent
@frame(0.98, 64, 64)
def law_outlawed_dissent():
    at(megaphone, 62, 64, 0.82)
    at(prohibit, 64, 64)


# Censorship
@frame(0.93, 70, 66)
def law_censorship():
    at(newspaper, 52, 62, 1.02)
    for y in (76, 92):
        P(box(18, y, 60, y + 9), 36, 0.8, 0.3)
    at(scissors, 90, 72, 0.9, -34)


# Right of Assembly
@frame(0.84, 67, 61)
def law_right_of_assembly():
    at(placard, 36, 46, 0.7, -7)
    at(flag, 92, 44, 0.74, 4)
    for x, k in ((28, "cap"), (100, "worker")):
        at(bust, x, 88, 0.62, 0, k)
    at(bust, 64, 88, 0.72, 0, "woman")


# Protected Speech
@frame(0.93, 64, 67)
def law_protected_speech():
    at(shield, 64, 64, 1.12, 0, bubble, 0.58)
