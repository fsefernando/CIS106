#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


LastNames = ["Bob", "Bill", "Joe", "Doe", "Smith",
              "John", "Garcia", "Brown", "Forest", "Gump"]


def DisplayNames(names):
    print("Last Names:")
    for index in range(len(names)):
        print(names[index])


def DisplayReverse(names):
    print("Last Names in Reverse:")
    for index in range(len(names) - 1, -1, -1):
        print(names[index])


def main():
    DisplayNames(LastNames)
    DisplayReverse(LastNames)


main()
