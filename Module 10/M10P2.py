#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def wallsquareFeet(Length, Width, Height):
    SquareFeet = 2 * Length * Height + 2 * Width * Height
    
    return SquareFeet

def CeilingFloorArea(Length, Width):
    Area = Length * Width
    
    return Area

RunProgram = input("Do you want to run the program? (Yes or No): ")

while RunProgram == "Yes":
    Length = float(input("Enter Room Length: "))
    Width = float(input("Enter Room Width:"))
    Height = float(input("Enter Room Height:"))
    
    SquareFeet = wallsquareFeet(Length, Width, Height)
    
    Gallons = SquareFeet / 50
    
    FloorArea = CeilingFloorArea(Length, Width)
    
    FloorGallons = FloorArea / 50
    
    print("Wall Square Feet:", SquareFeet)
    print("Gallons of Paint Needed", Gallons)
    
    print("Ceilling/Floor Area:", FloorArea)
    print("Gallons of Ceiling paint/floor: ", FloorGallons)    
    RunProgram = input("Do you want to run the program? (Yes or No): ")
    