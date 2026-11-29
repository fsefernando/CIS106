#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 22:17:56 2026

@author: egg
"""


def PayRate(Jobcode):
    if Jobcode == "A":
        Rate = 25
    elif Jobcode == "L":
        Rate = 30
    elif Jobcode == "J":
        Rate = 50

    return Rate

TotalGrossPay = 0

LastName = input("Enter Employee Last Name (Stop to end):")

while LastName != "Stop":
    Jobcode = input("Enter Job Code (L, A, J): ")
    Hours = float(input("Enter Hours Worked: "))
    
    Rate = PayRate(Jobcode)
    
    if Hours > 40:
        GrossPay = (40 * Rate) + ((Hours - 40) * Rate * 1.5)
    else:
        GrossPay = Hours * Rate
        
    print("Employee:", LastName)
    print("Gross Pay:", GrossPay)
    
    TotalGrossPay = TotalGrossPay + GrossPay
    
    LastName = input("Enter Employee Last Name (Stop to end): ")

print("Total Gross Pay:", TotalGrossPay)

