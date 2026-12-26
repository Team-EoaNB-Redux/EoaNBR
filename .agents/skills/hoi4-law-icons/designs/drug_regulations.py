"""Designs for drug_regulations. Shared motifs live in scripts/motifs.py."""

from motifs import (
    at,
    bottle,
    check,
    cross,
    frame,
    leaf,
    medjar,
    mug,
    padlock,
    pipe,
    poppy,
    prohibit,
    shield,
    syringe,
)


# Total Prohibition
@frame(0.98, 64, 64)
def law_total_prohibition():
    at(bottle, 44, 66, 0.7)
    at(pipe, 78, 72, 0.6)
    at(prohibit, 64, 64)


# Alcohol Banned
@frame(0.98, 64, 64)
def law_alcohol_banned():
    at(mug, 64, 66, 0.84)
    at(prohibit, 64, 64)


# Traditional Substances Only
def law_traditional_substances_only():
    at(pipe, 62, 74, 1.0)
    at(leaf, 98, 92, 0.48, 40)


# Drug Legalization
def law_drug_legalization():
    at(poppy, 50, 62, 1.02)
    at(check, 88, 88, 0.62)


# Controlled Substances
@frame(1.13, 66, 67)
def law_controlled_substances():
    at(medjar, 50, 62, 1.0)
    at(padlock, 90, 86, 0.6)


# Safe Injection Sites
@frame(0.98, 66, 64)
def law_safe_injection_sites():
    at(shield, 72, 66, 0.96, 0, cross, 0.6)
    at(syringe, 36, 62, 0.98, 12)
