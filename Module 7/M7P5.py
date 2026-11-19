#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 18:10:51 2026

@author: egg
"""

Continue = input("Would you like to continue ? Yes Or No: ")

TotalDiscount = 0

while Continue == "Yes":

    Quantity = int(input("Enter quantity: "))
    Price = float(input("Enter Price: $"))

    ExtendedPrice = Quantity * Price
    
    if ExtendedPrice > 10000:
        Discount = ExtendedPrice * 0.25
        
    else:
        Discount = ExtendedPrice * 0.10
    
    Total = ExtendedPrice - Discount

    print("Extended Price: $" , ExtendedPrice)
    print("Discount Amount: $" , Discount)
    print("Final Total: $" , Total)

    TotalDiscount = TotalDiscount + Discount
    
    Continue = input("Would you like to continue ? Yes Or No: ")
    
print("Total Discounts:" , TotalDiscount)
