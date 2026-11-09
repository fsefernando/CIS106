#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  8 19:15:25 2026

@author: egg
"""

Name = input("Enter Employee Last Name: ")
Salary = float(input("Enter Salary: $ "))
JobLevel = int(input("Enter Job Level: "))

if JobLevel >= 10:
    Rate = 0.25

elif JobLevel >= 5:
    Rate = 0.20

else:
    Rate = 0.10
    
Bonus = Salary * Rate

print(f"Employee Last Name: {Name}")
print(f"Bonus Amount:       ${Bonus:10.2f}")
