#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 16:51:39 2026

@author: egg
"""

Device = input("Enter Appliance Device Name:")
Cost = float(input("Enter Appliance Cost: $ "))
if Cost > 1000.00:
    Warranty = Cost * 0.10
else:
    Warranty = Cost * 0.05
Total = Cost + Warranty
print("Device name: ", Device)
print("Device Cost: $", Cost)
print("Warrenty Cost: $", Warranty)
print("Total With Warranty: $", Total)
