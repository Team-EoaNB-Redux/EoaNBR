"""Designs for welfare. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    at,
    bowl,
    box,
    bread,
    bust,
    coin,
    cyl,
    figure,
    frame,
    hand_out,
    heart,
    net,
    stack,
    umbrella,
)


# Charity Only
@frame(0.95, 59, 71)
def law_charity_only():
    with place(64, 82, 0, 0.98):
        bowl(False)
    at(coin, 64, 60, 0.36)
    at(hand_out, 50, 30, 0.72, 14, flip=False)


# Poor Laws
def law_poor_laws():
    at(bowl, 54, 62, 0.92)
    at(bread, 86, 96, 0.64)


# Income Security
def law_income_security():
    at(umbrella, 64, 60, 1.02)
    with place(46, 112):
        stack(4, 15, 6)
    with place(84, 112):
        stack(5, 15, 6)


# Safety Net
@frame(1, 64, 70)
def law_safety_net():
    at(figure, 64, 48, 0.74, 28)
    at(net, 64, 76, 1.02)


# Welfare State
def law_welfare_state():
    P([10, 46, 64, 14, 118, 46], 178, 2.2, 1, shadow=1.5)
    P([32, 42, 64, 23, 96, 42], 104, 1.1, 0.4)
    at(heart, 64, 35, 0.13, 0, 215)
    P(box(14, 45, 114, 54), 192, 1.4, 0.8)
    for x in (20, 108):
        P(box(x - 6, 54, x + 6, 106), 172, 1.5, 0.85, shade=cyl(x, 6))
    at(figure, 44, 82, 0.5, 0, "man")
    at(figure, 82, 82, 0.5, 0, "woman")
    at(figure, 63, 88, 0.36, 0, "child")
    P(box(10, 105, 118, 114), 180, 1.4, 0.85)


# Universal Basic Income
@frame(0.98, 64, 62)
def law_universal_basic_income():
    for x, k in ((28, "cap"), (64, "woman"), (100, "top")):
        at(bust, x, 48, 0.54, 0, k)
        at(coin, x, 94, 0.36)
