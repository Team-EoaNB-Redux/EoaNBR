"""Designs for bureaucracy. Shared motifs live in scripts/motifs.py."""

from bronze import P, line, place
from motifs import (
    at,
    barchart,
    bust,
    check,
    coin,
    doc,
    envelope,
    frame,
    gear,
    hand_out,
    medal,
    pencil,
    quill,
    rbox,
    signet,
    stack,
    stamp,
)


# Hereditary
@frame(1, 64, 71)
def law_hereditary():
    at(signet, 64, 64, 1.16)


# Venal Offices
@frame(1, 61, 67)
def law_venal_offices():
    at(stamp, 44, 60, 1.0)
    with place(90, 112):
        stack(7, 20, 7)


# Patronage
@frame(0.92, 60, 66)
def law_patronage():
    at(hand_out, 60, 92, 1.0)
    at(medal, 78, 46, 0.76)


# Appointments
@frame(1, 63, 59)
def law_appointments():
    at(envelope, 58, 74, 0.98)
    at(quill, 92, 52, 0.86, 28)


# Examinations
def law_examinations():
    at(doc, 50, 62, 1.04)
    at(check, 54, 84, 0.42, 0, 95, 14)
    at(pencil, 94, 66, 0.98, 18)


# Managerial
@frame(0.93, 64, 63)
def law_managerial():
    # organisation chart
    line("M 64 44 L 64 62 M 24 82 L 24 62 L 104 62 L 104 82 M 64 62 L 64 82", 5, 165, b=1.4, edge=0.8)
    P(rbox(40, 12, 88, 48, 4), 175, 2, 1, shadow=1.4)
    at(bust, 64, 32, 0.3)
    for x, f in ((24, gear), (64, lambda: barchart((26, 48, 72))), (104, coin)):
        P(rbox(x - 17, 80, x + 17, 114, 4), 140, 1.8, 0.95, shadow=1.3)
        at(f, x, 97, 0.27)
