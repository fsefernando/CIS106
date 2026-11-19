#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 18:10:51 2026

@author: egg
"""

Continue = input("Would you like to continue ? Yes Or No: ")

TotalGrossPay = 0
EmployeeCount = 0

while Continue == "Yes":
    LastName = input("Enter Last Name: ")
    HoursWorked = float(input ("Enter Hours Worked: "))
    RatePay = float(input("Enter Rate of Pay: "))
    
    if HoursWorked > 40:
        Grosspay = (40 * RatePay) + ((HoursWorked - 40) * RatePay * 1.5)
  
    else:
            Grosspay = HoursWorked * RatePay 

    print("Last Name:" , LastName)
    print("GrossPay:" , Grosspay)

    TotalGrossPay = TotalGrossPay + Grosspay
    EmployeeCount = EmployeeCount + 1 
    
    Continue = input("Would you like to enter another Employee ? Yes or No: ")


print("Total Gross Pay:" , TotalGrossPay)
print ("Employee Count: " , EmployeeCount)


if EmployeeCount > 0:
    AveragePay = TotalGrossPay / EmployeeCount
    print("Average Pay:" , AveragePay)
    