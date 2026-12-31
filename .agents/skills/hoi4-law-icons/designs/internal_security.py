"""Designs for internal_security. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, mark, oval, place
from motifs import (
    at,
    bell,
    bust,
    eye,
    frame,
    kepi,
    key,
    laurel,
    magnifier,
    prohibit,
    rifle,
    scroll,
    temple,
    wall,
    watchtower,
)


# No Home Affairs
@frame(0.98, 64, 64)
def law_no_home_affairs():
    at(eye, 64, 64, 0.82)
    at(prohibit, 64, 64)


# Guaranteed Liberties
@frame(0.87, 64, 71)
def law_guaranteed_liberties():
    at(laurel, 64, 66, 1.08)
    at(bell, 64, 60, 0.8)
    line("M 70 86 L 66 76 L 71 68 L 67 60", 2, 45, b=0.3, edge=0.1, shadow=0.1)


# Regional Bailiffs
@frame(0.92, 62, 65)
def law_regional_bailiffs():
    at(scroll, 48, 60, 0.92)
    line(oval(90, 52, 15), 4.6, 180, b=1.3, edge=0.85)
    for r in (-26, 2, 28):
        with place(90, 66, r):
            at(key, 0, 24, 0.48)


# National Guard
@frame(0.96, 64, 62)
def law_national_guard():
    at(temple, 64, 46, 0.84)
    at(rifle, 17, 66, 0.86, 0)
    at(rifle, 111, 66, 0.86, 0, flip=True)
    at(kepi, 64, 90, 0.72)


# Domestic Intelligence
@frame(1, 76, 76)
def law_domestic_intelligence():
    at(magnifier, 74, 74, 1.14, 0, eye, 0.5)


# Secret Police
def law_secret_police():
    at(bust, 64, 70, 1.16, 0, "fedora", 150)
    P("M 47 37 Q 64 43 81 37 Q 82 47 73 48 Q 66 47 64 43 Q 62 47 55 48 Q 46 47 47 37 Z", 45, 1.2, 0.5)
    for s in (-1, 1):
        mark(oval(64 + 8 * s, 42.5, 2.8, 1.6), 225)


# Police State
@frame(0.93, 64, 72)
def law_police_state():
    for s in (-1, 1):
        P([64 + 4 * s, 32, 64 + 54 * s, 14, 64 + 54 * s, 44], 200, 1.1, 0.5, metal=0.5)
    at(watchtower, 64, 62, 0.96)
    at(wall, 64, 104, 0.88, 0, 6, 2)
