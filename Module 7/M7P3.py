#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 17 10:36:21 2026

@author: egg
"""

Continue = input("Would you like to continue ? Yes Or No: ")

StudentCount = 0

while Continue == "Yes":
    LastName = input("Enter last name: ")
    ExamOne = float(input("Enter first exam score: "))
    ExamTwo = float (input("Enter second exam score: "))
    Average = (ExamOne + ExamTwo) / 2
    
    print("Last name: " , LastName)
    print("Average exam score: " , Average)

    StudentCount = StudentCount + 1 

    Continue = input("Would you like to enter another student ? Yes or No: ")

print("Number of students: " , StudentCount)
