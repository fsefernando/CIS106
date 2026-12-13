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

class Manager(Employee):
    def CalculateLongTermBonus(self):
        Bonus = self.pay * 0.40
        return Bonus

emp_1 = Employee("Bob", "JR", 50000)
emp_2 = Employee("Test", "User", 60000)

mgr_1 = Manager("John", "Doe", 80000)
mgr_2 = Manager("Phill", "Jones", 100000)

print("Employee:", emp_1.fullname())
print("Email:", emp_1.email)
print("Salary:", emp_1.pay)
print("Employee Bonus:", emp_1.CalculateBonus(0.10))
    
print()

print("Employee:", emp_2.fullname())
print("Email:", emp_2.email)
print("Salary:", emp_2.pay)
print("Employee Bonus:", emp_2.CalculateBonus(0.10))

print()

print("Manager:", mgr_1.fullname())
print("Email:", mgr_1.email)
print("Salary:", mgr_1.pay)
print("Long Term Bonus:", mgr_1.CalculateLongTermBonus())

print()

print("Manager:", mgr_2.fullname())
print("Email:", mgr_2.email)
print("Salary:", mgr_2.pay)
print("Long Term Bonus:", mgr_2.CalculateLongTermBonus())
