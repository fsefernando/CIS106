#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:36:33 2026

@author: egg
"""

FirstNumber = 1
SecondNumber = 1


for count in range (1, 21):
    print(FirstNumber)
    
    
    NextNumber = FirstNumber + SecondNumber
    FirstNumber = SecondNumber
    SecondNumber = NextNumber
    