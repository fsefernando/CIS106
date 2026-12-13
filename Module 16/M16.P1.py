#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


import tkinter as tk
from tkinter import messagebox


def CalculateDiscount(Quantity, Price, DiscountRate):
#calculate Total, Discount, Final Price

    TotalPrice = Quantity * Price
    DiscountAmount = TotalPrice * (DiscountRate / 100)
    DiscountedPrice = TotalPrice - DiscountAmount

    return DiscountAmount, DiscountedPrice


def FormatResults(Quantity, Price, DiscountRate):
#Answers
    DiscountAmount, DiscountedPrice = CalculateDiscount(
        Quantity, Price, DiscountRate
    )

    Results = "Quantity: {}\n".format(Quantity)
    Results += "Price: ${:.2f}\n".format(Price)
    Results += "Discount Amount: ${:.2f}\n".format(DiscountAmount)
    Results += "Discounted Price: ${:.2f}".format(DiscountedPrice)

    return Results


def DisplayResults():
#Read User Inputs, calculate,Display
    try:
        Quantity = int(QuantityEntry.get())
        Price = float(PriceEntry.get())
        DiscountRate = float(DiscountRateEntry.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a whole number for quantity and numbers for price and discount rate."
        )
        return

    Results = FormatResults(Quantity, Price, DiscountRate)

    ResultBox.delete("1.0", tk.END)
    ResultBox.insert(tk.END, Results)

    
    print(Results)


def CreateWindow():
#create app window/ inputs,results,widgets
    global QuantityEntry, PriceEntry, DiscountRateEntry, ResultBox

    window = tk.Tk()
    window.title("Discount Calculator")
    window.geometry("430x430")

    TitleLabel = tk.Label(
        window,
        text="Discount Calculator",
        font=("Arial", 16, "bold")
    )
    TitleLabel.pack(pady=12)

    QuantityLabel = tk.Label(window, text="Enter Quantity:")
    QuantityLabel.pack()
    QuantityEntry = tk.Entry(window, width=25)
    QuantityEntry.pack(pady=4)

    PriceLabel = tk.Label(window, text="Enter Price:")
    PriceLabel.pack()
    PriceEntry = tk.Entry(window, width=25)
    PriceEntry.pack(pady=4)

    DiscountRateLabel = tk.Label(window, text="Enter Discount Rate (%):")
    DiscountRateLabel.pack()
    DiscountRateEntry = tk.Entry(window, width=25)
    DiscountRateEntry.pack(pady=4)

    CalculateButton = tk.Button(
        window,
        text="Calculate Discount",
        command=DisplayResults
    )
    CalculateButton.pack(pady=10)

    ResultLabel = tk.Label(window, text="Results:", font=("Arial", 11, "bold"))
    ResultLabel.pack()

    ResultBox = tk.Text(window, width=45, height=7, wrap=tk.WORD)
    ResultBox.pack(padx=12, pady=8)

    window.mainloop()


if __name__ == "__main__":
    CreateWindow()