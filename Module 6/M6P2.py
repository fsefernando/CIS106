#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 19:15:23 2026

@author: egg
"""

Part = input("Enter Part Number:")
Quantity = int(input("Enter Quantity:"))
if Part == "10" or Part == "55":
    UnitCost = 1.00
    
elif Part == "80" or Part == "70": 
    UnitCost = 3.00

elif Part == "99":
    UnitCost = 2.00

else:
    UnitCost = 5.00

TotalCost = Quantity * UnitCost

print(f"Part Number: {Part}")
print(f"Unit Cost:   ${UnitCost:7.2f}")
print(f"Total Cost:  ${TotalCost:7.2f}")
