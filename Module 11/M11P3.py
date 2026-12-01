#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def CalculateCommission(Sales):
    if Sales > 100000:
        Commission = Sales * 0.10
    else:
        Commission = Sales * 0.05
        
    NextYearTarget = Sales + (Sales * 0.05)

    return Commission, NextYearTarget

def main():
    LastName = input("Enter SalesPerson Last Name:")
    Sales = float(input("Enter Total Sales:$"))
    
    Commission, NextYearTarget = CalculateCommission(Sales)
 
    print("SalesPerson:", LastName)
    print("Commission:", Commission)
    print("Next years Target:", NextYearTarget)
    
    
main()
