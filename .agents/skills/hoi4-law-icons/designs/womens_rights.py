"""Designs for womens_rights. Shared motifs live in scripts/motifs.py."""

from bronze import P, oval
from motifs import at, ballot_box, bust, cage, figure, frame, gear, key, mars, rbox, scales, venus


# Enforced Patriarchy
def law_enforced_patriarchy():
    at(figure, 28, 74, 0.72, 0, "woman")
    at(figure, 100, 74, 0.72, 0, "woman")
    at(figure, 64, 66, 0.92, 0, "top")


# Legal Guardianship
def law_legal_guardianship():
    at(cage, 64, 66, 1.02, 0, lambda: figure("woman"), 0.5)


# Propertied Women
def law_propertied_women():
    at(bust, 48, 66, 1.06, 0, "woman")
    at(key, 94, 78, 0.78, 12)


# Women in the Workforce
def law_women_in_the_workplace():
    at(gear, 64, 64, 1.18, 0, 46, 12, 0)
    P(oval(64, 64, 34), 92, 1.3, 0.5)
    at(bust, 64, 66, 0.68, 0, "woman")


# Women's Suffrage
def law_womens_suffrage():
    at(ballot_box, 64, 66, 1.04, 0, venus, 0.4)


# Gender Equality
@frame(0.86, 71, 65)
def law_gender_equality():
    at(venus, 34, 52, 0.84)
    at(mars, 92, 50, 0.84)
    for y in (100, 114):
        P(rbox(40, y - 4.5, 88, y + 4.5, 2), 205, 1.7, 0.95)


# Gender Equity
@frame(0.87, 64, 66)
def law_gender_equity():
    at(scales, 64, 64, 1.14, 0, 0, venus, mars, 0.34)
