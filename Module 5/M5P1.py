#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 11:49:19 2026

@author: egg
"""

Quantity = int(input("Enter quantity:" ))
if Quantity >= 1000:
    UnitPrice = 3.00
else: UnitPrice = 5.00
ExtendedPrice = Quantity * UnitPrice
Tax = ExtendedPrice * 0.07
Total = ExtendedPrice + Tax
print("Quantity: ", Quantity)
print("Unitprice: $ ", UnitPrice)
print("Extended price: $ ", ExtendedPrice)
print("Tax: $ ", Tax)
print("Total: $ ", Total)
