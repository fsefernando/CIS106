#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"

    def fullname(self):
        return "{} {}".format(self.first, self.last)

    def CalculateBonus(self, BonusRate):
        Bonus = self.pay * BonusRate
        return Bonus


emp_1 = Employee("BobJR", "Bill", 50000)
emp_2 = Employee("Test", "User", 60000)

print(emp_1.email)
print(emp_1.fullname())

print(emp_2.email)
print(emp_2.fullname())

BonusRate = float(input("Enter bonus rate (0.10 = 10%): "))

Bonus = emp_1.CalculateBonus(BonusRate)

print("Employee Bonus:", Bonus)
