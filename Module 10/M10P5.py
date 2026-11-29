#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def AssessedValue(County, MarketValue):
    if County == "Cook":
        Percent = 0.90
    elif County == "DuPage":
        Percent = 0.80
    elif County == "McHenry":
        Percent = 0.75
    elif County == "Kane":
        Percent = 0.60
    else:
        Percent = 0.70
        
    Assessed = MarketValue * Percent
    
    return Assessed

TotalMarketValue = 0
TotalAssessedValue = 0

RunProgram = input("Do you want to run the program? (Yes or No): ")

while RunProgram == "Yes":
    
    County = input("Enter County:")
    MarketValue = float(input("Enter Home Market Value: "))
    
    Assessed = AssessedValue(County, MarketValue)
    
    print("County:", County)
    print("Market Value:", MarketValue)
    print("Assessed Value:", Assessed)
    
    TotalMarketValue = TotalMarketValue + MarketValue
    TotalAssessedValue = TotalAssessedValue + Assessed
    
    RunProgram = input("Do you want to run the program? (Yes or No): ")
    
print("Total Market Values:", TotalMarketValue)
print("Total Assessed Values:", TotalAssessedValue)
