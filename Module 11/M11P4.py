#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def CalculateAverage(Score1, Score2, Score3):
    AverageScore = (Score1 + Score2 + Score3) / 3
    
    if AverageScore < 200:
        handicap = (200 - AverageScore) * 0.90
    else:
        handicap = 0
        
    AverageWithHandicap = AverageScore + handicap
    
    return AverageScore, AverageWithHandicap

def main():
    LastName = input("Enter Bowlers Last Name:")
    
    Score1 = float(input("Enter First Game Score:"))
    Score2 = float(input("Enter Second Game Score:"))
    Score3 = float(input("Enter Third Game Score:"))

    AverageScore, AverageWithHandicap = CalculateAverage(Score1, Score2, Score3)    

    print("Bowler:", LastName)
    print("Average Score:", round(AverageScore, 2))
    print("Average Score With Handicap:", round(AverageWithHandicap, 2))
    

main()