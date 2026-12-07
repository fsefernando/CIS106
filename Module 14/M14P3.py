#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


TuitionRates = {
    "I": 250.00,
    "O": 500.00,
    "X": 800.00,
    "G": 250.00
}

class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

    def CalculateTuition(self):
        Tuition = self.credits * TuitionRates[self.district]
        return Tuition


Student1 = Student("Bob", "Bill", "I", 12)
Student2 = Student("John", "Doe", "O", 15)
Student3 = Student("Brown", "Garcia", "X", 10)
Student4 = Student("Carlos", "Smith", "G", 12)

print("Student:", Student1.first, Student1.last)
print("District Code:", Student1.district)
print("Enrolled Credits:", Student1.credits)
print("Tuition Owed: $" + str(Student1.CalculateTuition()))

print()

print("Student:", Student2.first, Student2.last)
print("District Code:", Student2.district)
print("Enrolled Credits:", Student2.credits)
print("Tuition Owed: $" + str(Student2.CalculateTuition()))

print()

print("Student:", Student3.first, Student3.last)
print("District Code:", Student3.district)
print("Enrolled Credits:", Student3.credits)
print("Tuition Owed: $" + str(Student3.CalculateTuition()))

print()

print("Student:", Student4.first, Student4.last)
print("District Code:", Student4.district)
print("Enrolled Credits:", Student4.credits)
print("Tuition Owed: $" + str(Student4.CalculateTuition()))
