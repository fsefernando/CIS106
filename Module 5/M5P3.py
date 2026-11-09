#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 16:51:38 2026

@author: egg
"""

Quantity = int(input("Enter Book Order Quantity: "))
Cost = float(input("Cost per book: $"))
Total = Quantity * Cost
if Total > 50.00: 
    Shipping = 0.00
else: 
    Shipping = 25.00
print("Total: $", Total)
print("Shipping Charge: $", Shipping)    