"""Designs for worker_protections. Shared motifs live in scripts/motifs.py."""

from bronze import P, place
from motifs import (
    anchor,
    arrow,
    at,
    bag,
    box,
    bust,
    chain,
    crutch,
    factory,
    frame,
    gear,
    hardhat,
    prohibit,
    robotarm,
    stack,
    umbrella,
)


# No Worker Protections
@frame(0.98, 64, 64)
def law_no_worker_protections():
    at(hardhat, 64, 64, 0.86)
    at(prohibit, 64, 64)


# Workplace Safety Standards
@frame(1.10, 64, 68)
def law_workplace_safety_standards():
    at(gear, 64, 78, 0.84)
    at(hardhat, 64, 46, 0.92)


# Workers' Compensation
@frame(0.95, 62, 65)
def law_workers_compensation():
    at(crutch, 42, 64, 1.04, -12)
    at(bag, 82, 78, 0.74)


# Minimum Wage
@frame(1, 64, 72)
def law_minimum_wage():
    P(box(14, 100, 114, 108), 200, 1.6, 0.95)
    with place(46, 98):
        stack(6, 25, 8)
    at(arrow, 94, 66, 0.62, -90, 190, 12, 27)


# Employment Security
def law_employment_security():
    at(umbrella, 64, 60, 1.02)
    at(bust, 64, 88, 0.62, 0, "worker")


# Offshoring Protections
@frame(0.93, 66, 59)
def law_offshoring_protections():
    at(factory, 58, 48, 0.88)
    at(anchor, 88, 86, 0.62)
    chain(22, 92, 70, 104, 4, 3.8)


# Automation Protections
@frame(0.98, 64, 64)
def law_automation_protections():
    at(robotarm, 62, 66, 0.86)
    at(prohibit, 64, 64)
