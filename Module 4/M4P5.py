#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  2 14:43:05 2026

@author: egg
"""

FixedCosts = float(input("Enter fixed costs:$ "))
SellingPrice = float(input("Enter sale price per unit:$ "))
CostPerUnit = float(input("cost per unit:$ "))

BreakEven = FixedCosts / (SellingPrice - CostPerUnit)

print("to break even you need to sell: ", BreakEven)


