"""Designs for judicial_composition. Shared motifs live in scripts/motifs.py."""

from bronze import P
from motifs import at, bust, frame, gavel, handshake, laurel, magnifier, oak, scales, tablets


# Inquisitive
@frame(0.83, 60, 62)
def law_inquisitive():
    at(gavel, 44, 50, 0.82, -36)
    at(magnifier, 80, 80, 0.9, 0, None)


# Customary
@frame(0.94, 64, 59)
def law_customary():
    at(oak, 64, 50, 0.92)
    P("M 10 106 Q 64 90 118 106 L 112 116 L 16 116 Z", 125, 1.7, 0.95)
    at(scales, 64, 88, 0.56)


# Religious Law
def law_religious_law():
    at(tablets, 64, 58, 0.98)
    at(gavel, 78, 94, 0.62, -66)


# Restorative
@frame(0.87, 64, 67)
def law_restorative():
    at(laurel, 64, 62, 1.08)
    at(handshake, 64, 64, 0.82)


# Adversarial
@frame(0.92, 64, 56)
def law_adversarial():
    at(bust, 32, 82, 0.76, 0, "bowler")
    at(bust, 96, 82, 0.76, 0, "top")
    at(gavel, 64, 38, 0.66, -40)
