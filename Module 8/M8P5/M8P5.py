#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:39:11 2026

@author: egg
"""

StudentFile = open("StudentData.txt", "r")

TotalTuition = 0
StudentCount = 0

print("student", "Credits", "Tuition Owed")
 
for line in StudentFile:
    LastName = line.strip()
    DistrictCode = StudentFile.readline().strip()
    Credits = int(StudentFile.readline())
    
    
    if DistrictCode == "I":
        CostPerCredit = 250
    else:
        CostPerCredit = 500
        
    Tuiton = Credits * CostPerCredit
    TotalTuition = TotalTuition + Tuiton
    StudentCount = StudentCount + 1
    
    print(LastName, Credits, "${:.2f}".format(Tuiton))
    
StudentFile.close()

print("Total Tuiton Owed: ${:.2f}".format(TotalTuition))
print("Number Of Students:", StudentCount)

