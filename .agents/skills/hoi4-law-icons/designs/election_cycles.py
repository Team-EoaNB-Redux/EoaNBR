"""Designs for election_cycles. Shared motifs live in scripts/motifs.py."""

from motifs import at, ballot_box, bolt, calendar, chain, check, frame, padlock


# No Elections
@frame(1, 64, 61)
def law_no_elections():
    at(ballot_box, 64, 64, 1.02)
    chain(16, 44, 112, 104, 8, 3.6)
    chain(112, 44, 16, 104, 8, 3.6)
    at(padlock, 64, 74, 0.44)


# Snap Elections
def law_snap_elections():
    at(ballot_box, 56, 66, 0.98)
    at(bolt, 92, 76, 0.84, 6)


# Term & Snap Elections
def law_term_and_snap_elections():
    at(calendar, 57, 60, 1.02)
    at(bolt, 91, 77, 0.8, 6)


# Term Elections
def law_term_elections():
    at(calendar, 64, 62, 1.12, 0, False)
    at(check, 64, 78, 0.66, 0, 92, 15)
