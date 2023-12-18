#!/usr/bin/python3

import math
import sys

def description():
    print("USAGE")
    print("    ./103cipher message key flag")
    print()
    print("DESCRIPTION")
    print("    message   a message, made of ASCII characters")
    print("    key       the encryption key, made of ASCII characters")
    print("    flag      0 for the message to be encrypted, 1 to be decrypted")

def is_num(c):
    if c in "0123456789":
        return 1
    return 0

if __name__ == '__main__':
    pass
