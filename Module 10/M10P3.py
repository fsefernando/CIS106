#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def OutTheDoorPrice(MSRP, Make, Model, EvCode):
    
    if EvCode == "Y":
        DiscountPercent = 0.30
    elif Make == "Honda" and Model == "Accord":
        DiscountPercent = 0.10
    elif Make == "Toyota" and Model == "Rav4":
        DiscountPercent = 0.15
    else:
        DiscountPercent = 0.05
    Discount = MSRP * DiscountPercent
    
    NewMsrp = MSRP - Discount
    
    Tax = NewMsrp * 0.07
    
    Total = NewMsrp + Tax
    
    return Total

TotalMsrp = 0
TotalSalesPrice = 0

RunProgram = input("Do you want to run the program (Yes Or No): ")

while  RunProgram == "Yes":
    
    Make = input("Enter Vehicle Make: ")
    Model = input("Enter Vehicle Model: ")
    EvCode = input("Is the Vehicle Electric ? (Y/N): ")
    MSRP = float(input("Enter Vehicle MSRP: "))  
    
    Total = OutTheDoorPrice(MSRP, Make, Model, EvCode)
    
    print("Vehicle:", Make, Model)
    print("Out the Door Price: ", Total)
    
    TotalMsrp = TotalMsrp + MSRP
    TotalSalesPrice = TotalSalesPrice + Total
    
    RunProgram = input("Do you want to run the program ? (Yes or No): ")
    
print("Total Of all Msrps:", TotalMsrp)
print("Total Sales Price Of All Cars:", TotalSalesPrice)
    
