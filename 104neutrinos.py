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

def calculate_standart_deviation(sd, a, n, new_value):
    return math.sqrt((((sd ** 2 + a ** 2) * (n - 1) + new_value ** 2) / n) - (((a * (n - 1)) + new_value) / n) ** 2)

def calculate_root_mean(sd, a, n, new_value):
    return math.sqrt(((sd ** 2 + a ** 2) * (n - 1) + new_value ** 2) / n)

def neutrinos(n, a, h, sd):
    new_value = input("Enter next value: ")
    if (n < 0):
        exit(84)
    if new_value == "END":
        exit(0)
    try:
        new_value = int(new_value)
    except:
        exit(84)
    a = calculate_arithmetic_mean(n, a, new_value)
    h = calculate_harmonic_mean(n, h, new_value)
    sd = calculate_standart_deviation(sd, a, n, new_value)
    rm = calculate_root_mean(sd ,a ,n , new_value)
    n += 1
    print(f"\tNumbers of values:\t{n}")
    print(f"\tStandart deviation:\t{round(sd, 2)}")
    print(f"\tArithmetic mean:\t{round(a, 2)}")
    print(f"\tRoot mean square:\t{round(rm, 2)}")
    print(f"\tHarmonic mean:\t\t{round(h, 2)}")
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
    
