#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 16:51:39 2026

@author: egg
"""

LastName = input("Enter last name: ")
Dependants = int(input("Enter Number Of Dependents: "))
Gross = float(input("Enter Gross Income: $"))
AdjustedGross = Gross - Dependants * 12000.00
if AdjustedGross > 50000.00:
    Taxrate = 0.20
else:
    Taxrate = 0.10
IncomeTax = AdjustedGross * Taxrate
if IncomeTax < 0.00:
    IncomeTax = 100
print("Last Name: ", LastName)
print("Gross Income: $", Gross)
print("Number Of Dependants: ", Dependants)
print("Adjusted Gross Income: ",AdjustedGross)
print("Income Tax: $", IncomeTax)
