"""Designs for conscription_model. Shared motifs live in scripts/motifs.py."""

from motifs import (
    at,
    barrel,
    bust,
    figure,
    frame,
    helmet,
    hourglass,
    kepi,
    prohibit,
    rifle,
    scroll,
    shackles,
)


# Inherited Service
@frame(0.92, 61, 62)
def law_inherited_service():
    at(figure, 42, 62, 1.06, 0, "soldier")
    at(figure, 88, 74, 0.8, 0, "child")
    at(rifle, 66, 64, 0.98, 6)


# No Conscription
@frame(0.98, 64, 64)
def law_no_conscription():
    at(bust, 64, 68, 0.94, 0, "soldier", 182, 172)
    at(prohibit, 64, 64)


# Impressment
def law_impressment():
    at(kepi, 64, 42, 0.86)
    at(shackles, 64, 88, 0.9)


# Limited Conscription
@frame(0.95, 66, 65)
def law_limited_conscription():
    at(rifle, 36, 64, 1.0, -14)
    at(hourglass, 78, 66, 0.92)


# Service by Requirement
@frame(0.94, 62, 61)
def law_service_by_requirement():
    at(scroll, 50, 60, 0.94)
    at(helmet, 82, 88, 0.76)


# Scraping the Barrel
@frame(0.96, 62, 63)
def law_scraping_the_barrel():
    for x, r in ((46, -22), (62, -5), (80, 14)):
        at(rifle, x, 46, 0.68, r, flip=r > 0)
    at(barrel, 64, 80, 0.86)
