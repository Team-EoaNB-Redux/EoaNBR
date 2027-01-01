"""Designs for governance_principles. Shared motifs live in scripts/motifs.py."""

from motifs import at, frame, kepi, sword, temple


# Stratocracy
@frame(0.9, 64, 64)
def law_stratocracy():
    for x in (23, 105):
        at(sword, x, 68, 0.98)
    at(temple, 64, 88, 0.72)
    at(kepi, 64, 44, 0.76)
