#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  2 11:22:51 2026

@author: egg
"""

PurchasePrice = float(input("Whats the stocks purchase price: "))
CurrentStockPrice = float(input("Whats the current stock price: "))
QuantityOfshares = int(input("how many shares: "))
IncreaseOrDecrease = (CurrentStockPrice - PurchasePrice)
profitLoss = IncreaseOrDecrease * QuantityOfshares
print("your ProfitLoss: $", profitLoss)
if profitLoss > 0: print("you made a profit $", profitLoss)
if profitLoss < 0: print ("you lost: $", profitLoss)
