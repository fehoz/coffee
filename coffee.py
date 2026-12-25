#!/usr/bin/env python3
"""coffee: grams of ground coffee for a brew."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: water_ml, ratio."""
    return round(a/b,1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: coffee.py water_ml ratio")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams")
