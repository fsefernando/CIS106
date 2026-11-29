#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def TrainTicketPrice(Miles):
    if Miles >= 30:
        Price = 12
    elif Miles >= 20:
        Price = 10
    elif Miles >= 10:
        Price = 8
    else:
        Price = 5
        
    return Price

TotalTickets = 0

RunProgram = input("Do you want to run the program? (Yes or No): ")

while RunProgram == "Yes":
    LastName = input("Enter Passanger Last Name: ")
    Miles = float(input("Enter Miles from Downtown Chicago: ")) 
    
    Price = TrainTicketPrice(Miles)

    print("Passanger:", LastName)
    print("Ticket Price:", Price)

    TotalTickets = TotalTickets + Price
    
    RunProgram = input("Do you want to run the program? (Yes or No): ") 

print("Total price of all tickets:", TotalTickets)            