#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


LastNames = ["Bob", "Bill", "John", "Doe", "Smith",
              "John", "Garcia", "Brown", "Forest", "Gump"]

ExamScores = [89.67, 79.32, 92.99, 85.56, 95.48,
               88.45, 76.1, 97.58, 86.7, 40.67]


def DisplayNames(names, scores):
    print("Last Names and Exam Scores:")
    for index in range(len(names)):
        print(names[index], scores[index])


def DisplayReverse(names, scores):
    print("Last Names and Exam Scores in Reverse:")
    for index in range(len(names) - 1, -1, -1):
        print(names[index], scores[index])


def main():
    DisplayNames(LastNames, ExamScores)
    DisplayReverse(LastNames, ExamScores)


main()
