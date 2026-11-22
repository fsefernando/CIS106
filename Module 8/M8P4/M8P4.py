#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:36:33 2026

@author: egg
"""

OrderFile = open("OrderData.txt", "r")

TotalExtendedPrice = 0
OrderCount = 0

print("Item", "Quantiy", "Price", "Extended Price")

for line in OrderFile:
    Item = line.strip()
    Quantity = int(OrderFile.readline())
    Price = float(OrderFile.readline())
    
    ExtendedPrice = Quantity * Price
    TotalExtendedPrice = TotalExtendedPrice + ExtendedPrice
    OrderCount = OrderCount + 1 
    
    print(Item, Quantity, "${:.2f}".format(Price), "${:.2f}".format(ExtendedPrice))
    

OrderFile.close()

    
AverageOrder = TotalExtendedPrice / OrderCount


print("Total of all orders: ${:.2f}".format(TotalExtendedPrice))
print("Number Of Orders:", OrderCount)
print("Average Order: ${:.2f}".format(AverageOrder))

