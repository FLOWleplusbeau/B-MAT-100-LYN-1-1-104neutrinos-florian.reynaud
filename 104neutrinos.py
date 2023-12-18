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

def is_num(str):
    for c in str:
        if c in "0123456789":
            return 1
    return 0

def calculate_arithmetic_mean(n, a, new_value):
    return ((a * n) + new_value) / (n + 1)

def calculate_harmonic_mean(n, h, new_value):
    return (n + 1) / ((n / h) + (1 / new_value))

def neutrinos(n, a, h, sd):
    new_value = input("Enter next value: ")
    if new_value == "END":
        exit(0)
    a = calculate_arithmetic_mean(n, a, int(new_value))
    h = calculate_harmonic_mean(n, h, int(new_value))
    n += 1
    print(f"    Numbers of values:  {n}")
    print(f"    Standart deviation: {round(sd, 2)}")
    print(f"    Arithmetic mean:    {round(a, 2)}")
    print(f"    Harmonic mean:      {round(h, 2)}")
    print()
    neutrinos(n, a, h, sd)

if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        description()
        exit(0)
    if len(sys.argv) != 5:
        exit(84)
    n = sys.argv[1]
    a = sys.argv[2]
    h = sys.argv[3]
    sd = sys.argv[4]
    if not is_num(n) or not is_num(a) or not is_num(h) or not is_num(sd):
        exit(84)
    neutrinos(int(n), int(a), int(h), int(sd))
    
