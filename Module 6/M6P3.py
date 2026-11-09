#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 19:15:23 2026

@author: egg
"""

Principal = float(input("Enter Principal Amount:$"))
Years = int(input("Enter Years Untill Maturity:"))

if Principal > 100000 and Years == 5:
    Rate = 0.06
elif Principal >= 50000 and Principal <= 100000 and Years == 10:
    Rate = 0.05

elif Principal >= 50000 and Principal <= 100000 and Years == 5:
    Rate = 0.04

else:
    Rate = 0.02

Interest = Principal * Rate

print(f"Principal:       ${Principal:12.2f}")
print(f"Interest Rate:   {Rate * 100:11.2f}%")
print(f"Interest Amount: ${Interest:12.2f}")
