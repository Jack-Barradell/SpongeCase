#! /usr/bin/env python3

import sys
import pyperclip

def help():
    print ("UsAgE: SpOnGeCaSe \"<TeXt>\"")

def main():

    if len(sys.argv) < 2:
        help()

    combined = ' '.join(sys.argv[1:])
    all_lower = combined.lower()
    next_upper = True
    final = ""
    for char in all_lower:
        if not char.isalpha():
            final += char 
            continue
        if next_upper:
            final += char.upper()
            next_upper = False
        else:
            final += char
            next_upper = True 
    print("SpOnGe VeRsIoN: {}".format(final))
    pyperclip.copy(final)
    print("It Is On YoUr ClIpBoArD")

if __name__ == '__main__':
    main()
