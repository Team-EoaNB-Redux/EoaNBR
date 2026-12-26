"""Designs for migration. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, mark, place
from motifs import (
    arrow,
    at,
    barrier,
    boot,
    box,
    bust,
    doc,
    frame,
    hand_out,
    passport,
    rbox,
    shovel,
    stamp,
    steamer,
    suitcase,
    sun,
    wall,
)


# No Borders
@frame(0.94, 64, 62)
def law_no_borders():
    # fence torn open by a road
    P("M 52 116 L 58 42 L 70 42 L 78 116 Z", 118, 1.2, 0.8)
    for y in (52, 66, 84, 104):
        mark(box(62.6, y, 65.6, y + 6 + (y - 50) * 0.06), 205)
    for s in (-1, 1):
        with place(64, 0, 0, s, 1):
            for x, r in ((52, 0), (39, 3), (26, 20)):
                with place(x, 102, -r):
                    P([-4, 0, -4, -52, 0, -60, 4, -52, 4, 0], 165, 1.4, 0.85)
            line("M 18 66 L 56 62 M 20 88 L 56 84", 4.4, 180, b=1.1, edge=0.7)
    at(sun, 64, 28, 0.4)


# Encouraged Immigration
@frame(0.77, 64, 58)
def law_encouraged_immigration():
    at(steamer, 64, 46, 0.98)
    at(hand_out, 62, 98, 0.92)


# No Migration Controls
@frame(0.90, 63, 60)
def law_no_migration_controls():
    at(barrier, 66, 70, 0.96, 0, True)
    at(arrow, 84, 98, 0.56)


# Regulated Migration
@frame(1.08, 61, 60)
def law_regulated_migration():
    at(passport, 50, 60, 0.98, -6)
    at(stamp, 90, 80, 0.72, 10)


# Quota Migration
def law_quota_migration():
    for x in (32, 64, 96):
        at(bust, x, 46, 0.6, 0, "cap", 158 if x < 90 else 92)
    P(rbox(14, 78, 114, 92, 5), 96, 1.6, 0.95, shadow=1.3)
    P(rbox(17, 81, 80, 89, 3), 205, 1.3, 0.3)
    for x in range(30, 114, 12):
        mark(box(x, 95, x + 2, 103), 180)
    P([74, 110, 86, 110, 80, 96], 200, 1.1, 0.7)


# Contract Labor
@frame(1, 57, 63)
def law_contract_labor():
    at(shovel, 34, 64, 0.98, -20)
    at(doc, 74, 60, 0.94, 5, 5, True)


# Closed Borders
@frame(1, 64, 69)
def law_closed_borders():
    at(wall, 64, 84, 0.98)
    for x in (24, 50, 78, 104):
        line(f"M {x} 58 L {x} 26", 3.4, 160, b=1, edge=0.7)
    for y in (32, 44):
        line(f"M 14 {y} L 114 {y}", 2.2, 185, b=0.6, edge=0.6)
        for x in range(20, 114, 11):
            line(f"M {x - 3} {y - 4} L {x + 3} {y + 4} M {x + 3} {y - 4} L {x - 3} {y + 4}", 1.7, 205, b=0.4, edge=0.4)


# Deportation
@frame(0.92, 61, 61)
def law_deportation():
    at(boot, 42, 50, 0.84, -24)
    at(suitcase, 88, 84, 0.62, 18)
    line("M 58 98 L 48 104 M 62 108 L 54 114 M 98 48 L 106 42", 3, 190, b=0.8, edge=0.5)
