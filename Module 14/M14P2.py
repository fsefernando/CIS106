#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

    def CalculateTuition(self):
        if self.district == "I":
            Tuition = self.credits * 250.00
        else:
            Tuition = self.credits * 500.00

        return Tuition


Student1 = Student("Bob", "Bill", "I", 12)
Student2 = Student("John", "Doe", "O", 15)

print("Student:", Student1.first, Student1.last)
print("District Code:", Student1.district)
print("Enrolled Credits:", Student1.credits)
print("Tuition Owed: $" + str(Student1.CalculateTuition()))

print()

print("Student:", Student2.first, Student2.last)
print("District Code:", Student2.district)
print("Enrolled Credits:", Student2.credits)
print("Tuition Owed: $" + str(Student2.CalculateTuition()))
