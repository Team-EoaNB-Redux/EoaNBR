"""Designs for monetary_system. Shared motifs live in scripts/motifs.py."""

from bronze import P, bead, line, mark, oval, place
from motifs import at, box, chain, coin, crown, cut, frame, ingot, moon, note, starm, sun


# No Standard
@frame(1.11, 65, 64)
def law_no_standard():
    at(coin, 46, 48, 0.62, 0, None)
    with place(46, 48):
        P(cut(oval(0, 0, 12), box(-5, -5, 5, 5)), 205, 1.2, 0.5)
        P(box(-5, -5, 5, 5), 45, 0.6, 0.2)
    # cowrie, bead ring and hacksilver
    with place(92, 46, 24):
        P("M 0 -30 C 24 -26 24 24 0 30 C -24 24 -24 -26 0 -30 Z", 185, 2.4, 1, bulge=24, shadow=1.4)
        P("M -2.6 -22 Q 3 0 -2.6 22 L 2.6 22 Q 8 0 2.6 -22 Z", 60, 0.8, 0.3)
        for y in range(-16, 18, 6):
            line(f"M -6 {y} L 0 {y} M 4 {y} L 9 {y}", 1.6, 85, b=0.3, edge=0.1, shadow=0.1)
    with place(42, 92):
        P([-24, -8, -8, -18, 18, -12, 24, 8, 4, 18, -20, 12], 150, 2.4, 0.95, bulge=8, shadow=1.3)
        mark([-14, -4, 8, -8, 12, 4, -8, 7], 195)
    with place(90, 90):
        line(oval(0, 0, 15), 8, 170, b=2, edge=0.95, bulge=18, shadow=1.2)


# Single Commodity Standard
@frame(1, 64, 59)
def law_single_commodity_standard():
    at(ingot, 40, 90, 0.62)
    at(ingot, 88, 90, 0.62)
    at(ingot, 64, 62, 0.68)
    at(sun, 64, 32, 0.32)


# Dual Commodity Standard
def law_dual_commodity_standard():
    at(coin, 44, 58, 0.72, 0, lambda: sun(200), 172, 0.62)
    at(coin, 84, 74, 0.72, 0, lambda: moon(205), 120, 0.72)


# Mixed Standard
@frame(1, 64, 59)
def law_mixed_standard():
    at(note, 64, 46, 0.94, -8)
    at(ingot, 64, 86, 0.98)


# Fiat Standard
def law_fiat_standard():
    at(note, 70, 74, 0.86, 12)
    at(note, 64, 58, 0.98, -6, crown)


# Pegged Currency
def law_pegged_currency():
    at(coin, 40, 40, 0.6)
    at(coin, 88, 88, 0.6, 0, starm, 150, 0.6)
    chain(54, 54, 76, 76, 3, 4.2)
