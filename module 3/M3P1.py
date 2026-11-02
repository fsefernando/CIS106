#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""
ticker = input("Enter stock ticker: ")
shares = int(input("Enter number of shares: "))
cost = float(input("Enter cost per share: "))
investment = shares * cost
print("Stock:", ticker)
print("Total investment: $", investment)
