#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""



def ExtendedPrice(Quantity, Price):
    Total = Quantity * Price
    
    
    if Total > 10000:
        Total = Total * 0.90
        
        
    return Total


GrandTotal = 0

Quantity = int(input("Enter Quantity (0 to stop): "))
 
while Quantity != 0:
    price = float(input("Enter Unit Price: "))
    
    
    total = ExtendedPrice(Quantity, price)


    print("Quantity:", Quantity)
    print("Price:", price)
    print("Extended Price:", total)

    GrandTotal = GrandTotal + total

    Quantity = int(input("Enter Quantity (0 to stop): "))

print("Total Extended Price: ", GrandTotal)
