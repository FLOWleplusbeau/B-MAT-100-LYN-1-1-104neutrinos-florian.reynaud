#!/usr/bin/python3

import math
import sys

def description():
    print("USAGE")
    print("    ./104neutrinos n a h sd")
    print()
    print("DESCRIPTION")
    print("    n    number of values")
    print("    a    arithmetic mean")
    print("    h    harmonic mean")
    print("    sd   standard deviation")

def is_num(c):
    if c in "0123456789":
        return 1
    return 0

if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        description()
        exit(0)
