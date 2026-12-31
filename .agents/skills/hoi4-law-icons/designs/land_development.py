"""Designs for land_development. Shared motifs live in scripts/motifs.py."""

from bronze import P, oval
from motifs import (
    arrow,
    at,
    boards,
    box,
    crane,
    crate,
    dividers,
    factory,
    flats,
    frame,
    house,
    oak,
    rbox,
    skyscraper,
    starm,
    wall,
)


# Unregulated Development
def law_unregulated_development():
    at(flats, 84, 58, 0.78, 7)
    at(house, 40, 62, 0.62, -9)
    at(house, 66, 92, 0.52, 6)


# Urban Planning
@frame(0.98, 68, 67)
def law_urban_planning():
    P(rbox(14, 20, 100, 112, 3), 185, 1.8, 1, shadow=1.5)
    for x, w in ((19, 24), (49, 20), (75, 20)):
        for y, h in ((25, 18), (49, 32), (87, 20)):
            P(box(x, y, x + w, y + h), 88 + (x + y) % 22, 1, 0.35)
    at(tree_plan, 59, 65)
    at(dividers, 88, 66, 0.98, -12)


def tree_plan():
    for x, y in ((-5, -7), (5, 0), (-4, 8)):
        P(oval(x, y, 4.6), 195, 1.4, 0.3, bulge=16)


# Building Codes
@frame(1, 61, 65)
def law_building_codes():
    at(house, 50, 54, 0.88)
    at(boards, 82, 82, 0.72)


# Municipal Zoning
def law_municipal_zoning():
    # plan divided into permitted uses
    P(rbox(12, 12, 116, 116, 4), 178, 1.9, 1, shadow=1.5)
    for x, y, f, s in ((38, 38, house, 0.42), (90, 38, factory, 0.42), (38, 90, oak, 0.42), (90, 90, skyscraper, 0.42)):
        P(box(x - 23, y - 23, x + 23, y + 23), 98, 1.1, 0.4)
        at(f, x, y, s)


# State-Directed Development
@frame(0.94, 64, 64)
def law_state_directed_development():
    at(crane, 64, 62, 1.04)
    at(flats, 76, 92, 0.46)
    at(crate, 99, 70, 0.34, 0, starm, 0.62)


# Growth Controls
@frame(0.89, 64, 67)
def law_growth_controls():
    at(flats, 44, 58, 0.62)
    at(skyscraper, 66, 52, 0.76)
    at(flats, 88, 62, 0.56)
    at(wall, 64, 100, 0.9, 0, 6, 3)
    at(arrow, 18, 58, 0.3, 0, 200, 14, 30)
    at(arrow, 110, 58, 0.3, 180, 200, 14, 30)
