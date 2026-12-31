"""Designs for work_hours. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import P, line, place
from motifs import (
    at,
    box,
    calendar,
    candle,
    clock,
    cyl,
    flame,
    frame,
    heart,
    palm,
    palmtree,
    pram,
    sun,
)


# No Work Time Limit
@frame(1, 63, 59)
def law_no_work_time_limit():
    # candle burning at both ends
    with place(64, 64, 58):
        P(box(-9, -30, 9, 30), 200, 1.8, 1, shade=cyl(0, 9, 28), shadow=1.4)
        for s in (-1, 1):
            with place(0, 0, 0, 1, s):
                P("M -9 -30 Q 0 -36 9 -30 L 9 -18 Q 6 -10 4 -18 Q 0 -22 -2 -14 Q -6 -8 -9 -18 Z", 218, 1, 0.3)
                line("M 0 -30 L 0 -36", 2, 60, b=0.3, edge=0.2)
    at(flame, 100, 40, 0.42)
    at(flame, 25, 82, 0.42)


# Weekly Rest Day
def law_weekly_rest_day():
    at(calendar, 56, 70, 0.98)
    at(sun, 92, 40, 0.56)


# Work Week Limitations
def law_work_week_limitations():
    at(clock, 64, 64, 1.12, 0, 120, -90, 150, (-90, 120))


# Right to Rest
@frame(0.84, 64, 59)
def law_right_to_rest():
    at(palmtree, 26, 62, 0.8, -4)
    at(palmtree, 102, 62, 0.8, 4, flip=True)
    P("M 24 66 Q 64 130 104 66 Q 64 98 24 66 Z", 195, 2, 1, bulge=10, shadow=1.5, shade=lambda x, y: 20 * np.sin(x * 0.5))


# Parental Leave
@frame(1, 68, 75)
def law_parental_leave():
    at(pram, 62, 68, 1.02)


# Voluntary Work
@frame(0.95, 55, 64)
def law_voluntary_work():
    at(palm, 64, 64, 1.12)
    at(heart, 64, 78, 0.3, 0, 215)
