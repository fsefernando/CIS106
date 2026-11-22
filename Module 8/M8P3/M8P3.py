#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:36:33 2026

@author: egg
"""

EmployeeBonuses = open("EmployeeBonuses.txt", "r")

TotalBonus = 0 

print("Employee", "Salary", "Bonus")

for line in EmployeeBonuses:
    LastName = line.strip()
    Salary = float(EmployeeBonuses.readline())
    
    
    if Salary >=  100000:
        BonusRate = 0.20
    elif Salary >= 50000:
        BonusRate = 0.15
    else:
        BonusRate = 0.10
        
    Bonus = Salary * BonusRate
    TotalBonus = TotalBonus + Bonus

    print(LastName, "${:.2f}".format(Salary), "${:.2f}".format(Bonus))
    
EmployeeBonuses.close()

print("Total Bonuses Paid: ${:.2f}".format(TotalBonus))

