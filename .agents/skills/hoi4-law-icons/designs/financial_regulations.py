"""Designs for financial_regulations. Shared motifs live in scripts/motifs.py."""

from motifs import at, barchart, book_open, coin, dice, eye, frame, gavel, magnifier, percent, safe


# No Financial Regulations
@frame(1, 66, 69)
def law_no_financial_regulations():
    at(dice, 46, 74, 0.82, -8, 5)
    at(dice, 88, 48, 0.62, 14, 3)
    at(coin, 94, 92, 0.42)


# Usury Laws
@frame(0.89, 64, 54)
def law_usury_laws():
    at(coin, 50, 74, 0.86, 0, percent)
    at(gavel, 84, 46, 0.86, -44)


# Financial Disclosure
@frame(1, 60, 71)
def law_financial_disclosure():
    at(book_open, 60, 58, 0.98)
    at(eye, 72, 98, 0.62)


# Prudential Regulations
def law_prudential_regulations():
    at(safe, 64, 64, 1.1)


# Investment Regulations
@frame(0.94, 65, 77)
def law_investment_regulations():
    at(barchart, 54, 60, 0.92, 0, (20, 34, 48, 66))
    at(magnifier, 82, 78, 0.8)
