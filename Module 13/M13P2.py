#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


StudentGrades = {
    "Bob": [88, 90, 85],
    "Bill": [95, 92, 89],
    "John": [76, 80, 78],
    "Doe": [91, 88, 94],
    "Carlos": [84, 86, 90]
}

def CalculateAverages(StudentGrades):
    StudentAverages = []

    for Name, Grades in StudentGrades.items():
        Average = (Grades[0] + Grades[1] + Grades[2]) / 3
        StudentAverages.append([Name, round(Average, 2)])

    return StudentAverages

StudentAverages = CalculateAverages(StudentGrades)

print("Student Name\tGrade Average")

for Student in StudentAverages:
    print(Student[0], "\t\t", Student[1])

Grade1Total = 0
Grade2Total = 0
Grade3Total = 0
NumberStudents = 0

for Name, Grades in StudentGrades.items():
    Grade1Total = Grade1Total + Grades[0]
    Grade2Total = Grade2Total + Grades[1]
    Grade3Total = Grade3Total + Grades[2]
    NumberStudents = NumberStudents + 1

ClassAverage1 = Grade1Total / NumberStudents
ClassAverage2 = Grade2Total / NumberStudents
ClassAverage3 = Grade3Total / NumberStudents

print("\nClass Average for Grade 1:", round(ClassAverage1, 2))
print("Class Average for Grade 2:", round(ClassAverage2, 2))
print("Class Average for Grade 3:", round(ClassAverage3, 2))
