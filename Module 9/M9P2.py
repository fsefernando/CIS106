#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""

def BattingAverage(Hits, AtBats):
    Average = Hits / AtBats
    
    return Average



PlayerCount = 0

LastName = input("Enter Player Last Name(Stop to end):")

while LastName != "Stop":
    Hits = int(input("Enter Number Of Hits:"))
    AtBats = int(input("Enter Number Of AtBats:"))
    
    
    Average = BattingAverage(Hits, AtBats)
    
    print("Player:", LastName)
    print("Batting Average:", Average)

    PlayerCount = PlayerCount + 1

    LastName = input("Enter Player Last Name: (Stop to end):")
    
print("Number Of Players Entered:", PlayerCount)

