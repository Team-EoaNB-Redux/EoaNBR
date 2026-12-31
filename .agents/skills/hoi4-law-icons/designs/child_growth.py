"""Designs for child_growth. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, oval, place
from motifs import (
    apple,
    at,
    books,
    clock,
    cylh,
    drum,
    figure,
    frame,
    gear,
    globe,
    gradcap,
    hammer,
    pencil,
    rbox,
    rifle,
    seal,
    slate,
)


# Child Soldiers Allowed
@frame(1, 61, 62)
def law_child_soldiers_allowed():
    at(rifle, 98, 60, 0.94, 10)
    at(drum, 52, 72, 0.98)


# Child Labor Allowed
@frame(1, 70, 66)
def law_child_labor_allowed():
    at(gear, 84, 48, 0.8)
    at(figure, 38, 66, 1.0, 0, "child")
    at(hammer, 84, 84, 0.72, 24)


# Restricted Child Labor
@frame(1, 70, 69)
def law_restricted_child_labor():
    at(figure, 40, 64, 1.04, 0, "child")
    at(clock, 86, 70, 0.72, 0, 90, 0, 150, (0, 90))


# Compulsory Primary School
def law_compulsory_primary_school():
    at(slate, 60, 56, 0.96)
    with place(54, 58):
        line("M -24 14 L -14 -14 L -4 14 M -20 5 L -8 5", 3.6, 215, b=0.4, edge=0.1, shadow=0.1)
        line("M 10 -14 L 10 14 M 10 -12 Q 26 -13 22 -3 Q 20 0 10 0 Q 28 0 26 8 Q 24 13 10 12", 3.6, 215, b=0.4, edge=0.1, shadow=0.1)
    at(apple, 94, 90, 0.54)


# Compulsory Secondary School
@frame(1, 65, 70)
def law_compulsory_secondary_school():
    at(books, 60, 78, 1.0, 0, 3)
    at(globe, 60, 40, 0.5, 0, 150, True)
    at(pencil, 104, 66, 0.86, 10)


# Compulsory Tertiary Education
def law_compulsory_tertiary_education():
    at(gradcap, 64, 40, 0.98)
    with place(64, 90, -8):
        P(rbox(-46, -12, 46, 12, 5), 188, 2, 1, shade=cylh(0, 12, 36), shadow=1.4)
        for s in (-1, 1):
            P(oval(46 * s, 0, 4.4, 12), 130 if s > 0 else 205, 1.2, 0.7)
        P(rbox(-9, -14, 9, 14, 2), 120, 1.3, 0.7)
        seal(9)
