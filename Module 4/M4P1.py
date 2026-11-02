#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  2 10:57:43 2026

@author: egg
"""

ExamOne = float(input("First exam score: "))
ExamTwo = float(input("Second exam score: "))
ExamOneWeight = (ExamOne * 0.60)
ExamTwoWeight = (ExamTwo * 0.40)
FinalGrade = (ExamOneWeight + ExamTwoWeight)
print("Your weighted grade:", FinalGrade)
