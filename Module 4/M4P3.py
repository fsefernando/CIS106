#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  2 11:53:38 2026

@author: egg
"""

MealTotal = float(input("Enter total of your meal: $"))

print()

Tip15 = MealTotal * 0.15
Tip18 = MealTotal * 0.18
Tip20 = MealTotal * 0.20

Total15 = MealTotal + Tip15
Total18 = MealTotal + Tip18
Total20 = MealTotal + Tip20

print("Meal price:$",MealTotal)
print("15% tip: $", Tip15)
print("total with 15% tip: $",Total15)

print()

print("Meal price: $", MealTotal)
print("18% tip: $", Tip18)
print("total with 18% tip: $",Total18)

print()

print("Meal price: $", MealTotal)
print("20% tip: $", Tip20)
print("total with 20% tip: $",Total20)


