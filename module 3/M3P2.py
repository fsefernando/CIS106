#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""
lastname = input("Enter your last name: ")
midterm = float(input("Enter your midterm score:"))
final = float(input("Enter your final score: "))
total = (midterm * 0.40) + (final * 0.60)
print("Student:", lastname)
print("Total exam score:", total)
