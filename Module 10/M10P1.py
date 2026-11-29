#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def NextMonthSales(Month, Sales):
    if Month == "Jan" or Month == "Feb" or Month == "Mar":
        ForeCastPercent = 0.10
    elif Month == "Apr" or Month == "May" or Month == "Jun":
        ForeCastPercent = 0.15
    elif Month == "Jul" or Month == "Aug" or Month == "Sep":
        ForeCastPercent = 0.20
    elif Month == "Oct" or Month == "Nov" or Month == "Dec":
        ForeCastPercent = 0.25
        
    NextSales = Sales * (1 + ForeCastPercent)
    
    return NextSales

RunProgram = input("Do you want to run the program? (Yes or No): ")

while RunProgram == "Yes":
    LastName = input("Enter Employee Last Name: ")
    Month = input("Enter Month (Jan, Feb, Mar, ect.): ")
    Sales = float(input("Enter Current Sales: "))
    
    Forecast = NextMonthSales(Month, Sales)
    
    print("Employee:", LastName)
    print("Next Months Sales Forecast:", Forecast)
    
    RunProgram = input("Do you want to run the program? (Yes or No): ")
    