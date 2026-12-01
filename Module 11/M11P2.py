#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""

def CalculateScores(Score1, Score2, Score3):
    TotalPoints = Score1 + Score2 + Score3
    Average = TotalPoints / 3
    
    return TotalPoints, Average

def main():
    LastName = input("Enter Student Last Name:")
    
    Score1 = float(input("Enter First Exam Score:"))
    Score2 = float(input("Enter Second Exam Score:"))
    Score3 = float(input("Enter Third Exam Score:"))
    
    TotalPoints, Average = CalculateScores(Score1, Score2, Score3)
    
    print("Student:", LastName)
    print("Total Points:", TotalPoints)
    print("Average Exam Score: ", Average)
    
main()
    