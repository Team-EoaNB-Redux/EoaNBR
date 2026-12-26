"""Designs for army_model. Shared motifs live in scripts/motifs.py."""

from bronze import P, bead, mark, place
from motifs import (
    at,
    bag,
    box,
    bust,
    coronet,
    frame,
    helmet,
    kepi,
    pitchfork,
    rbox,
    rifle,
    sabre,
    shield,
    spear,
    sword,
)


# Feudal Levies
@frame(1.10, 69, 60)
def law_feudal_levies():
    at(pitchfork, 64, 64, 1.02, 42)
    at(spear, 64, 64, 0.98, -42)
    at(shield, 64, 66, 0.72, 0, coronet, 0.55)


# National Militia
@frame(0.96, 64, 65)
def law_national_militia():
    for x, r in ((30, -12), (64, 0), (98, 12)):
        at(rifle, x, 52, 0.76, r)
    for x in (34, 94):
        at(bust, x, 80, 0.72, 0, "cap")
    at(bust, 64, 84, 0.86, 0, "bowler")


# Professional Army
@frame(1.10, 64, 69)
def law_professional_army():
    at(rifle, 64, 66, 1.02, 47)
    at(rifle, 64, 66, 1.02, -47, flip=True)
    at(kepi, 64, 60, 0.82)


# Private Military
@frame(1, 64, 71)
def law_private_military():
    at(sabre, 64, 62, 1.02, 46)
    at(sabre, 64, 62, 1.02, -46, flip=True)
    at(bag, 64, 74, 0.72)


# Abolished Army
@frame(1.14, 73, 64)
def law_abolished_army():
    # snapped sword over an empty helmet
    with place(42, 48, -28):
        P("M -7 34 L -7 -8 L -2 -16 L 1 -6 L 7 -18 L 7 34 Z", 196, 1.2, 0.95)
        P(rbox(-24, 32, 24, 40, 3), 172, 1.6, 0.85)
        P(box(-4.5, 40, 4.5, 60), 118, 1.3, 0.8)
        bead(0, 64, 7)
    with place(88, 34, 58):
        P("M -7 24 L -7 -12 L 0 -30 L 7 -12 L 7 16 L 2 24 L -2 14 Z", 200, 1.2, 0.95)
        mark([0, -28, 6, -12, 6, 14, 0, 16], 136)
    at(helmet, 82, 92, 0.72, 172)
