#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 13:30:01 2026

@author: egg
"""

import tkinter as tk
from pathlib import Path
# Save The Results in File
RESULTS_FILE = Path(__file__).resolve().parent / "DiscountResults.txt"

#Custom Gui if you're reading this happy holidays :D
WINDOW_BG = "#650B16"
TEXT_GREEN = "#D8F5D0"
BUTTON_GREEN = "#2E8B57"
BUTTON_TEXT = "#FFFFFF"
ENTRY_BG = "#FFF8E7"
ENTRY_TEXT = "#174A2B"
RESULT_BG = "#39070E"


def CalculateDiscount(Quantity, Price, DiscountRate):
# Calculate Total,Discount,FinalPrice
    TotalPrice = Quantity * Price
    DiscountAmount = TotalPrice * (DiscountRate / 100)
    DiscountedPrice = TotalPrice - DiscountAmount

    return DiscountAmount, DiscountedPrice


def FormatResults(Quantity, Price, DiscountRate):
# Format Discount Results
    DiscountAmount, DiscountedPrice = CalculateDiscount(
        Quantity, Price, DiscountRate
    )

    Results = "Quantity: {}\n".format(Quantity)
    Results += "Price: ${:.2f}\n".format(Price)
    Results += "Discount Amount: ${:.2f}\n".format(DiscountAmount)
    Results += "Discounted Price: ${:.2f}".format(DiscountedPrice)

    return Results


def SaveResults(Results, FileName=RESULTS_FILE):
    
# Save results create file if missing
    with open(FileName, "a", encoding="utf-8") as ResultsFile:
        ResultsFile.write(Results + "\n" + ("-" * 30) + "\n")


def SetStatus(Message, TextColor=TEXT_GREEN):

    StatusLabel.config(text=Message, fg=TextColor)


def CalculateResults():
# read user input, calculate and display result, and save
    try:
        Quantity = int(QuantityEntry.get())
        Price = float(PriceEntry.get())
        DiscountRate = float(DiscountRateEntry.get())
    except ValueError:
        SetStatus(
            "Please enter a whole number for quantity and numbers for price and discount rate.",
            "#FFE08A"
        )
        return

    Results = FormatResults(Quantity, Price, DiscountRate)

    ResultBox.delete("1.0", tk.END)
    ResultBox.insert(tk.END, Results)
    
# Print results console/newGUI
    print(Results)

    try:
        SaveResults(Results)
    except OSError as Error:
        SetStatus("The results could not be saved: {}".format(Error), "#FFE08A")
        return

    SetStatus("Results saved to DiscountResults.txt.")


def CreateWindow():
# Arrange input results widget
    global QuantityEntry, PriceEntry, DiscountRateEntry, ResultBox, StatusLabel

    window = tk.Tk()
    window.title("Discount Calculator - Save Results")
    window.geometry("470x500")
    window.configure(bg=WINDOW_BG)

    TitleLabel = tk.Label(
        window,
        text="Discount Calculator",
        font=("Arial", 16, "bold"),
        bg=WINDOW_BG,
        fg=TEXT_GREEN)
    
    TitleLabel.pack(pady=14)

    QuantityLabel = tk.Label(
        window, text="Enter Quantity:", bg=WINDOW_BG, fg=TEXT_GREEN)
    
    QuantityLabel.pack()
    QuantityEntry = tk.Entry(
        window, width=25, bg=ENTRY_BG, fg=ENTRY_TEXT,
        insertbackground=ENTRY_TEXT)
    
    QuantityEntry.pack(pady=4)

    PriceLabel = tk.Label(
        window, text="Enter Price:", bg=WINDOW_BG, fg=TEXT_GREEN)
    
    PriceLabel.pack()
    PriceEntry = tk.Entry(
        window, width=25, bg=ENTRY_BG, fg=ENTRY_TEXT,
        insertbackground=ENTRY_TEXT)
    
    PriceEntry.pack(pady=4)

    DiscountRateLabel = tk.Label(
        window, text="Enter Discount Rate (%):", bg=WINDOW_BG, fg=TEXT_GREEN)
    
    DiscountRateLabel.pack()
    DiscountRateEntry = tk.Entry(
        window, width=25, bg=ENTRY_BG, fg=ENTRY_TEXT,
        insertbackground=ENTRY_TEXT)
    
    DiscountRateEntry.pack(pady=4)

    CalculateButton = tk.Button(
        window,
        text="Calculate and Save",
        command=CalculateResults,
        bg=BUTTON_GREEN,
        fg=BUTTON_TEXT,
        activebackground="#3AA76D",
        activeforeground=BUTTON_TEXT,
        relief=tk.RAISED,
        padx=10)

    CalculateButton.pack(pady=12)

    ResultLabel = tk.Label(
    window,
    text="Results:",
    font=("Arial", 11, "bold"),
    bg=WINDOW_BG,
        fg=TEXT_GREEN)

    ResultLabel.pack()

    ResultBox = tk.Text(
        window,
        width=48,
        height=7,
        wrap=tk.WORD,
        bg=RESULT_BG,
        fg=TEXT_GREEN,
        insertbackground=TEXT_GREEN,
        relief=tk.SOLID,
        borderwidth=1)
    
    ResultBox.pack(padx=12, pady=8)

    StatusLabel = tk.Label(
        window,
        text="Enter the values above, then calculate.",
        bg=WINDOW_BG,
        fg=TEXT_GREEN,
        wraplength=430)
    
    StatusLabel.pack(pady=5)

    window.mainloop()


if __name__ == "__main__":
    CreateWindow()