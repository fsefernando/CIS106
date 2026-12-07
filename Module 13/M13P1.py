#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 10:33:59 2026

@author: egg
"""

StudentGrades = {
    "Bob": 88,
    "Bill": 95,
    "John": 76,
    "Doe": 91,
    "Carlos": 84
}

print("Student Name\tGrade")

TotalGrades = 0
NumberStudents = 0

for Name, Grade in StudentGrades.items():
    print(Name, "\t\t", Grade)
    TotalGrades = TotalGrades + Grade
    NumberStudents = NumberStudents + 1

ClassAverage = TotalGrades / NumberStudents

print("\nClass Average:", ClassAverage)
