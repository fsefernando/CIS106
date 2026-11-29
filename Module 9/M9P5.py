#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 22:17:56 2026

@author: egg
"""

def TuitionOwed(CreditHours, DisctricCode):
    if DisctricCode == "I":
        Tuition = CreditHours * 250
    elif DisctricCode == "O":
        Tuition = CreditHours * 550
        
    return Tuition

TotalTuiton = 0

LastName = input("Enter Student Last Name (Stop to end):")

while LastName != "Stop":
    CreditHours = int(input("Enter Credit Hours: "))
    DisctricCode = input("Enter Disctrict Code (I or O): ")
    
    Tuiton = TuitionOwed(CreditHours, DisctricCode)
    
    print("Student:", LastName)
    print("Tuiton Owed:", Tuiton)
    
    TotalTuiton = TotalTuiton + Tuiton
    
    LastName = input("Enter Student Last Name (Stop to end): ")
    
print("Total Tuiton Owed:", TotalTuiton)

