#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 11:47:35 2026

@author: egg
"""

Total = 0
Tax = 0

def CalculateTotal(Quantity, Price):
    global Total
    global Tax
    
    Total = Quantity * Price
    Tax = Total * 0.07
    
    
def main():
    Quantity = int(input("Enter Quantity:"))
    Price = float(input("Enter Unit Price:$"))
    
    CalculateTotal(Quantity, Price)
    
    print("Total:", round(Total, 2))
    print("Tax:", round(Tax, 2))
    
main()
