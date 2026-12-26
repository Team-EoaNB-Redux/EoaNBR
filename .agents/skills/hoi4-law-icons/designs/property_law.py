"""Designs for property_law. Shared motifs live in scripts/motifs.py."""

from bronze import P, line
from motifs import (
    arc,
    at,
    bulb,
    doc,
    frame,
    handshake,
    house,
    key,
    oak,
    padlock,
    shield,
    sword,
    temple,
)


# Arbitrary Enforcement
@frame(0.98, 61, 62)
def law_arbitrary_enforcement():
    at(doc, 60, 68, 1.0, -5, 5, False, 150)
    at(sword, 70, 56, 0.98, 202, 212)


# Customary Tenure
@frame(0.97, 64, 59)
def law_customary_tenure():
    at(oak, 58, 52, 0.94)
    P("M 10 104 Q 64 88 118 104 L 114 114 L 14 114 Z", 125, 1.7, 0.95)
    P("M 80 110 L 82 74 Q 94 62 104 76 L 107 110 Z", 165, 2.2, 1, bulge=10)
    line(arc(94, 87, 6, 0, 330), 2.6, 85, b=0.5, edge=0.1, shadow=0.1)


# State Ownership & Leasing
@frame(0.96, 66, 58)
def law_state_ownership_and_leasing():
    at(temple, 58, 52, 0.96)
    at(key, 88, 80, 0.7, -42)


# Cooperative Ownership
def law_cooperative_ownership():
    at(house, 64, 42, 0.68)
    at(handshake, 64, 92, 1.02)


# Property Rights
@frame(0.96, 64, 69)
def law_property_rights():
    at(shield, 64, 66, 1.08, 0, house, 0.52)


# Intellectual Property Protections
def law_intellectual_property_protections():
    at(bulb, 52, 58, 0.94)
    at(padlock, 90, 88, 0.56)
