"""Designs for industrial_policy. Shared motifs live in scripts/motifs.py."""

from bronze import place
from motifs import (
    anvil,
    arrow,
    at,
    cloche,
    frame,
    gear,
    hardhat,
    pickaxe,
    sewing,
    shovel,
    sledge,
    wheat,
)


# No Focus
@frame(1.18, 64, 64)
def law_no_focus():
    for j in range(4):
        with place(64, 64, 90 * j + 45):
            at(arrow, 34, 0, 0.44, 0, 185, 11, 24)
    at(gear, 64, 64, 0.52)


# Agriculture Focus
def law_agriculture_focus():
    at(gear, 64, 64, 1.14, 0, 46, 12, 33, 145, False)
    for x, r in ((48, -20), (80, 20), (64, 0)):
        at(wheat, x, 66, 0.72, r)


# Extraction Focus
@frame(1.18, 67, 69)
def law_extraction_focus():
    at(shovel, 64, 72, 0.94, -44)
    at(pickaxe, 64, 72, 0.98, 44)
    at(hardhat, 64, 46, 0.76)


# Light Industry Focus
def law_light_industry_focus():
    at(sewing, 60, 64, 0.98)


# Heavy Industry Focus
@frame(0.92, 63, 64)
def law_heavy_industry_focus():
    at(gear, 82, 46, 0.74)
    at(anvil, 58, 88, 0.94)
    at(sledge, 48, 46, 0.72, -38)


# Services Focus
@frame(1.11, 64, 67)
def law_services_focus():
    at(cloche, 64, 66, 1.04)
