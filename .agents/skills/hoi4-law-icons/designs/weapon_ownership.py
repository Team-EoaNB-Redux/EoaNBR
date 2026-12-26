"""Designs for weapon_ownership. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import at, badge, crate, doc, frame, house, padlock, pistol, rifle, starm


# Military & Security Only
@frame(1.10, 64, 67)
def law_military_and_security_only():
    at(rifle, 64, 64, 1.02, 47)
    at(rifle, 64, 64, 1.02, -47, flip=True)
    at(badge, 64, 64, 0.76)


# Firearm Licensing
@frame(0.95, 66, 68)
def law_firearm_licensing():
    at(doc, 52, 56, 0.94, -4, 5, True)
    at(pistol, 80, 88, 0.72)


# Gun Control
@frame(1, 61, 70)
def law_gun_control():
    at(pistol, 62, 56, 1.0)
    at(padlock, 56, 88, 0.6)


# Unregulated Firearms
@frame(1, 67, 64)
def law_unregulated_firearms():
    at(pistol, 58, 56, 0.86, 24)
    at(pistol, 70, 74, 0.86, 24, flip=True)


# Mandatory Ownership
@frame(1, 63, 68)
def law_mandatory_ownership():
    at(house, 64, 78, 0.8)
    at(rifle, 64, 34, 0.94, 82)


# Gun Handouts
@frame(1, 64, 60)
def law_gun_handouts():
    for x, r in ((44, -16), (64, 0), (84, 16)):
        at(rifle, x, 46, 0.68, r)
    P([24, 62, 104, 62, 98, 82, 30, 82], 70, 1, 0.9)
    with place(64, 86, 0, 1, 0.62):
        crate(starm, 0.36)
