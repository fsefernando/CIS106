#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 11:49:31 2026

@author: egg
"""

Item = input("Enter Item A Or B: ")
quantity = int(input("Enter Quantity: "))
if Item == "A": 
    Unitprice = 10.00
else:
    Unitprice = 20.00
ExtendedPrice = Unitprice * quantity
print("Item: ", Item)
print("Quantity: ", quantity)
print("Unit Price: $", Unitprice)
print("Extended Price: $", ExtendedPrice)
