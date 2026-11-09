#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 19:15:19 2026

@author: egg
"""

Quantity = int(input("Enter Number of Widgets: "))
if Quantity > 1000:
    price = 10
elif Quantity >= 5000:
    price = 20
else: 
    price = 30 
    
ExtendedPrice = Quantity * price
TaxAmount = ExtendedPrice * 0.07
Total = ExtendedPrice + TaxAmount

print(f"Extended Price: {ExtendedPrice:12.2f}")
print(f"Tax Amount:     {TaxAmount:12.2f}")
print(f"Total:          {Total:12.2f}")
