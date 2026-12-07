#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


PlayerBattingAverages = {}

PlayerFile = open("PlayerBattingAverages.txt", "r")

for Line in PlayerFile:
    Name, Average = Line.strip().split(",")
    PlayerBattingAverages[Name] = float(Average)

PlayerFile.close()

def PrintBattingAverages(PlayerBattingAverages):
    print("Player Name\tBatting Average")

    for Name, Average in PlayerBattingAverages.items():
        print(Name, "\t\t", Average)

PrintBattingAverages(PlayerBattingAverages)
