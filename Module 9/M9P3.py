#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def MilesPerGallon(Miles, Gallons):
    MPG = Miles / Gallons
    
    return MPG

TripCount = 0

Destination = input("Enter Destination City (Stop to end): ")


while Destination != "Stop":
    Miles = float(input("Enter Miles Travled: "))
    Gallons = float(input ("Enter Gallons Used: "))
    
    
    MPG = MilesPerGallon(Miles, Gallons)
    print("Destination:", Destination)
    print("Miles Travled:", Miles)
    print("Miles Per Gallon:", MPG)
    
    TripCount =  TripCount + 1
    
    Destination = input("Enter Destination City (Stop to end): ")
    
    
print("Number Of Trips Entered:", TripCount)

