"""Designs for colonization. Shared motifs live in scripts/motifs.py."""

from bronze import line
from motifs import (
    at,
    bust,
    cart_wagon,
    crane,
    crown,
    flag,
    frame,
    globe,
    octopus,
    palmtree,
    pickaxe,
    pith,
    prohibit,
    rifle,
    sailship,
    shackles,
    strings,
    temple,
    waves,
)


# No Colonial Affairs
@frame(0.98, 64, 64)
def law_no_colonial_affairs():
    at(pith, 64, 66, 0.86)
    at(prohibit, 64, 64)


# Frontier Colonization
@frame(1, 61, 67)
def law_frontier_colonization():
    at(cart_wagon, 64, 66, 1.02)


# Indirect Colonization
@frame(0.94, 64, 61)
def law_indirect_colonization():
    at(bust, 64, 84, 0.8, 0, "crown")
    line("M 33 36 L 40 96 M 95 36 L 88 96 M 64 34 L 64 50", 1.8, 185, b=0.4, edge=0.5)
    at(strings, 64, 46, 0.86)


# Colonial Resettlement
@frame(0.84, 74, 57)
def law_colonial_resettlement():
    at(palmtree, 92, 58, 0.96)
    at(sailship, 50, 70, 0.84)
    at(waves, 60, 107, 0.96, 0, 1)


# Colonial Exploitation
def law_colonial_exploitation():
    at(pickaxe, 64, 72, 0.94, 44)
    at(rifle, 64, 72, 0.9, -44, flip=True)
    at(pith, 64, 46, 0.86)


# Nation Building
@frame(0.94, 64, 64)
def law_nation_building():
    at(crane, 64, 62, 1.04)
    at(temple, 78, 86, 0.66)


# Neo-Imperialism
@frame(0.96, 64, 67)
def law_neo_imperialism():
    at(globe, 64, 80, 0.9)
    at(octopus, 64, 48, 0.92)


# Decolonization
@frame(0.93, 69, 62)
def law_decolonization():
    at(flag, 68, 52, 0.92)
    at(shackles, 64, 94, 0.72, 0, True)
