#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def LoadScores():
    LastNames = []
    ExamScores = []

    ScoreFile = open("LastNamesScores.txt", "r")

    for line in ScoreFile:
        if line.strip() != "":
            data = line.strip().split(",")

            LastNames.append(data[0])
            ExamScores.append(float(data[1]))

    ScoreFile.close()

    return LastNames, ExamScores


def DisplayHighestScore(names, scores):
    HighVar = 0
    HighIndex = 0

    for index in range(len(scores)):
        if scores[index] > HighVar:
            HighVar = scores[index]
            HighIndex = index

    print("Highest Score:", names[HighIndex], HighVar)


def DisplayLowestScore(names, scores):
    LowVar = 999
    LowIndex = 0

    for index in range(len(scores)):
        if scores[index] < LowVar:
            LowVar = scores[index]
            LowIndex = index

    print("Lowest Score:", names[LowIndex], LowVar)


def main():
    LastNames, ExamScores = LoadScores()

    DisplayHighestScore(LastNames, ExamScores)
    DisplayLowestScore(LastNames, ExamScores)


main()
