#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:36:31 2026

@author: egg
"""


Principal = float(input ("Enter Principal Amount: "))
Rate = float(input ("Enter Rate: "))


BeginningBalance = Principal
TotalInterest = 0 

print("Year", "Beginning Balance", "Ending Balance")

for Year in range(1,6):
    Interest = BeginningBalance * Rate
    EndingBalance = BeginningBalance + Interest
    TotalInterest = TotalInterest + Interest
    
    print(Year, "${:.2f}".format(BeginningBalance), "${:.2f}".format(EndingBalance))

    BeginningBalance = EndingBalance 
    
print("Total Interest Earned: ${:.2f}".format(TotalInterest))

