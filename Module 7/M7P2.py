#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 17 10:36:21 2026

@author: egg
"""

Start = int(input("Enter Start Value: "))
End = int(input("Enter End Value: "))
Increment = int(input("Enter Increment Value: "))

while Start <= End:
    print(Start)
    Start = Start + Increment
    