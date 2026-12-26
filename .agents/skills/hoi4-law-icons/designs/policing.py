"""Designs for policing. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, bead, oval, place, star
from motifs import (
    at,
    badge,
    bag,
    cyl,
    eye,
    frame,
    helmet,
    lantern,
    rbox,
    rifle,
    shackles,
    starm,
    truncheon,
)


# Communal Policing
@frame(1, 67, 61)
def law_communal_policing():
    at(lantern, 48, 68, 0.96)
    at(truncheon, 92, 62, 1.0, 14)


# Local Police Force
@frame(1, 64, 61)
def law_local_police_force():
    # custodian helmet
    with place(64, 66, 0, 1.06):
        P("M -30 22 C -36 -14 -20 -42 0 -44 C 20 -42 36 -14 30 22 Z", 128, 2.4, 1, bulge=18, shade=cyl(0, 32, 34), shadow=1.5)
        P(rbox(-5, -52, 5, -42, 3), 180, 1.4, 0.8)
        P("M -32 14 Q 0 22 32 14 L 33 23 Q 0 32 -33 23 Z", 90, 1.2, 0.6)
        P("M -38 22 Q 0 34 38 22 Q 46 34 36 38 Q 0 48 -36 38 Q -46 34 -38 22 Z", 160, 2, 0.95, bulge=14)
        P(star(0, -6, 17, 8, 0.72), 205, 1.6, 0.7)
        P(oval(0, -6, 7.5), 110, 1, 0.4)
        bead(0, -6, 3.6)


# Dedicated Police Force
def law_dedicated_police_force():
    at(badge, 50, 56, 0.96)
    at(shackles, 78, 92, 0.72)


# Paramilitary Police
@frame(0.95, 65, 65)
def law_paramilitary_police():
    at(rifle, 98, 64, 1.0, 12)
    P(rbox(18, 22, 76, 116, 9), 150, 2.4, 1, shadow=1.6, shade=cyl(47, 29, 34))
    P(rbox(26, 32, 68, 52, 4), 70, 1.2, 0.5, shade=lambda x, y: 40 * np.exp(-(((x + y - 80) / 5) ** 2)))
    at(starm, 47, 82, 0.44)


# Private Police
@frame(1, 61, 64)
def law_private_police():
    at(badge, 48, 60, 1.0, 0, eye, 0.36)
    at(bag, 90, 84, 0.62)
