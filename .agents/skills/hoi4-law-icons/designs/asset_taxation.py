"""Designs for asset_taxation. Shared motifs live in scripts/motifs.py."""

from bronze import P, line
from motifs import at, chest, coin, cylh, frame, house, prohibit, rbox, sheaf, tag


# No Asset Taxation
@frame(0.98, 64, 64)
def law_no_asset_taxation():
    at(house, 64, 64, 0.76)
    at(prohibit, 64, 64)


# Yield Tithe
@frame(0.92, 58, 64)
def law_yield_tithe():
    at(sheaf, 54, 62, 0.78)
    at(coin, 92, 88, 0.5)


# Land Assessment
@frame(0.95, 64, 65)
def law_land_assessment():
    # surveyor's level above ploughed fields
    P("M 8 116 Q 64 78 120 116 Z", 118, 1.8, 0.95)
    for a, b in ((30, 44), (52, 58), (76, 70), (98, 84)):
        line(f"M {a} 115 L {b} 99", 2.4, 195, b=0.6, edge=0.25)
    line("M 64 48 L 34 102 M 64 48 L 94 102 M 64 48 L 64 98", 5.6, 178, b=1.5, edge=0.95)
    P(rbox(50, 42, 78, 52, 3), 165, 1.6, 0.9)
    P(rbox(30, 18, 90, 40, 5), 165, 2.1, 1, shade=cylh(29, 11, 40), shadow=1.3)
    P(rbox(88, 14, 102, 44, 3), 200, 1.6, 0.8)
    P(rbox(20, 23, 32, 35, 2), 195, 1.4, 0.8)


# Property Valuation
@frame(0.96, 64, 62)
def law_property_valuation():
    at(house, 56, 56, 1.0)
    at(tag, 86, 94, 0.62, -8)


# Wealth Tax
def law_wealth():
    at(chest, 64, 70, 1.06)
