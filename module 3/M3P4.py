#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""
make = input("Enter car make: ")
model = input("Enter car model: ")
msrp = float(input("Enter car MSRP: "))
discount = float(input("enter discount in decimal form: "))

DiscountAmount = msrp * discount
finalprice = msrp - DiscountAmount

print("make:", make)
print("model:", model)
print("MSRP: $", msrp)
print("discount amount: $", DiscountAmount)
print("discount percent:", discount)
print("final discounted price: $", finalprice)
