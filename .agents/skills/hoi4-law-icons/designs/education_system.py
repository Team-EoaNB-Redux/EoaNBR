"""Designs for education_system. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    at,
    book_open,
    cane,
    church,
    coronet,
    figure,
    flag,
    frame,
    gradcap,
    leaf,
    school,
    shield,
    stack,
    sun,
)


# Informal Schooling
@frame(1, 60, 65)
def law_informal_schooling():
    at(figure, 40, 66, 0.98, 0, "old")
    at(cane, 58, 76, 0.62)
    at(figure, 88, 78, 0.72, 0, "child")
    P("M 74 48 L 84 40 L 100 40 L 100 14 L 58 14 L 58 40 L 72 40 Z", 180, 1.6, 0.95)
    at(leaf, 79, 27, 0.2, 20)


# Religious Schools
@frame(0.89, 64, 63)
def law_religious_schools():
    at(church, 58, 48, 0.8)
    at(book_open, 64, 92, 0.86)


# Elite Schools
@frame(0.92, 64, 66)
def law_elite_schools():
    at(coronet, 64, 24, 0.44)
    at(shield, 64, 74, 0.92, 0, book_open, 0.56)


# Private Schools
@frame(0.92, 64, 64)
def law_private_schools():
    at(school, 60, 52, 0.94)
    with place(84, 116):
        stack(3, 19, 6)
    with place(106, 114):
        stack(2, 12, 6)


# Public Schools
@frame(0.97, 62, 63)
def law_public_schools():
    at(flag, 88, 34, 0.5)
    at(school, 62, 72, 1.0)


# Subsidized Tertiary
@frame(1, 64, 68)
def law_subsidized_tertiary():
    with place(38, 116):
        stack(4, 19, 7)
    with place(64, 116):
        stack(5, 19, 7)
    with place(90, 116):
        stack(4, 19, 7)
    at(gradcap, 64, 46, 1.04)


# Universal Education
@frame(0.92, 64, 63)
def law_universal_education():
    at(sun, 64, 48, 0.86, 0, 200, 14)
    at(book_open, 64, 84, 1.02)
