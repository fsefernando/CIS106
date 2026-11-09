#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 19:15:24 2026

@author: egg
"""

Quantity = int(input("Enter How Many Tickets: "))

if Quantity >= 25: 
    Price = 50

elif Quantity >= 10: 
    Price = 60
    
elif Quantity >= 5:
    Price = 70
    
else:
    Price = 75
    
ExtendedPrice = Quantity * Price

print(f"Quantity:          {Quantity}")
print(f"Price Per Ticket: ${Price:7.2f}")
print(f"Total Cost:       ${ExtendedPrice:7.2f}")
