#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""

def CalculateDiscount(Quantity, Price, DiscountRate):
    TotalPrice = Quantity * Price
    DiscountAmount = TotalPrice * (DiscountRate / 100)
    DiscountedPrice = TotalPrice - DiscountAmount
    
    return DiscountAmount, DiscountedPrice

def Main():
    Quantity = int(input("Enter Quantity: "))
    Price = float(input("Enter Price:$"))
    DiscountRate = float(input("Enter Discount Rate: "))
    
    DiscountAmount, DiscountedPrice, = CalculateDiscount(Quantity, Price, DiscountRate)
    
    print("Quantity:", Quantity)
    print("Price:$", Price)
    print("Discount Amount:", DiscountAmount)
    print("Discounted Price:", DiscountedPrice)
    
    
Main()
