"""Designs for healthcare. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, oval, place
from motifs import (
    at,
    box,
    briefcase,
    coin,
    cross,
    frame,
    hand_out,
    heart,
    leaf,
    mortar,
    scales,
    umbrella,
    windows,
)


# Traditional Remedies
@frame(1.10, 64, 68)
def law_traditional_remedies():
    at(mortar, 58, 70, 0.98)
    at(leaf, 98, 92, 0.46, 32)


# Charity Clinics
@frame(1, 62, 73)
def law_charity_clinics():
    at(hand_out, 62, 94, 1.0)
    at(heart, 74, 48, 0.72)
    at(cross, 74, 45, 0.34, 0, 215)


# Private Healthcare
@frame(1, 64, 72)
def law_private_healthcare():
    with place(56, 66):
        at(briefcase, 0, 0, 0.94)
        P(oval(0, 10, 16), 200, 1.5, 0.6)
        at(cross, 0, 10, 0.26, 0, 100)
    at(coin, 94, 92, 0.48)


# Mixed System Healthcare
@frame(0.88, 64, 66)
def law_mixed_system_healthcare():
    at(scales, 64, 64, 1.12, 0, 0, cross, coin, 0.32)


# Universal Healthcare
@frame(1, 64, 61)
def law_universal_healthcare():
    at(umbrella, 64, 58, 1.02)
    at(cross, 64, 80, 0.5, 0, 200)


# National Health Service
def law_national_health_service():
    # public hospital
    P(box(14, 60, 114, 112), 145, 1.8, 1, shadow=1.5)
    windows(20, 68, 2, 2, 12, 18, 7, 10)
    windows(90, 68, 2, 2, 12, 18, 7, 10)
    P(box(42, 34, 86, 112), 168, 1.9, 0.95, shadow=1.3)
    P(box(38, 28, 90, 36), 195, 1.3, 0.8)
    P(oval(64, 58, 17), 205, 1.5, 0.6)
    at(cross, 64, 58, 0.28, 0, 100)
    P(box(56, 88, 72, 112), 66, 1, 0.5)
    P(box(10, 111, 118, 117), 185, 1.1, 0.8)
    line("M 64 28 L 64 12", 2.4, 170, b=0.6, edge=0.6)
    P("M 65 11 Q 74 8 82 12 L 82 22 Q 74 18 65 22 Z", 195, 1, 0.7)
