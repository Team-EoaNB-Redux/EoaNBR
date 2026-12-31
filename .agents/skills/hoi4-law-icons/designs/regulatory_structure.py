"""Designs for regulatory_structure. Shared motifs live in scripts/motifs.py."""

import numpy as np
from bronze import line
from motifs import (
    at,
    book,
    carrot,
    clipboard,
    coin,
    cycle,
    frame,
    gauge,
    gear,
    magnifier,
    megaphone,
    starm,
    warning,
)


# Self-Regulation
@frame(0.93, 64, 64)
def law_self_regulation():
    at(cycle, 64, 64, 1.1, 0, 2)
    at(gear, 64, 64, 0.62)


# Command-and-Control
def law_command_and_control():
    at(book, 44, 72, 0.88, -6, starm, 0.4)
    at(megaphone, 84, 48, 0.76, -10)


# Performance-Based
@frame(1, 64, 72)
def law_performance_based():
    at(gauge, 64, 72, 1.08)


# Incentive-Based
@frame(1.10, 56, 70)
def law_incentive_based():
    line("M 14 104 L 92 24", 7, 145, b=1.8, edge=0.95, shade=lambda x, y: 14 * np.sin(x * 0.7))
    line("M 90 26 L 90 46", 1.8, 190, b=0.4, edge=0.5)
    at(carrot, 90, 80, 0.74)
    at(coin, 40, 42, 0.42)


# Management-Based
def law_management_based():
    at(clipboard, 52, 62, 1.02)
    at(gear, 90, 88, 0.6)


# Responsive and Risk-Based
@frame(1, 76, 76)
def law_responsive_and_risk_based():
    at(magnifier, 74, 74, 1.12, 0, warning, 0.46)
