"""Designs for commodity_regulations. Shared motifs live in scripts/motifs.py."""

from bronze import place
from motifs import at, barrel, check, clipboard, crate, frame, padlock, sack, seal, tag


# No Commodity Regulations
def law_no_commodity_regulations():
    at(barrel, 40, 48, 0.72)
    at(crate, 90, 60, 0.6)
    at(sack, 62, 86, 0.6)


# Quality Standards
@frame(1, 63, 73)
def law_quality_standards():
    at(crate, 56, 64, 1.0)
    with place(90, 84, 0, 1.6):
        seal(14)
    at(check, 90, 84, 0.26, 0, 215, 15)


# Price Controls
@frame(0.96, 60, 63)
def law_price_controls():
    at(tag, 60, 54, 1.04, -6)
    at(padlock, 86, 88, 0.58)


# Production Quotas
def law_production_quotas():
    at(clipboard, 42, 60, 0.92)
    at(barrel, 88, 78, 0.78)
