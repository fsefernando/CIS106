#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


def LoadPlayers():
    PlayerNames = []
    BattingAverages = []

    PlayerFile = open("Players.txt", "r")

    for line in PlayerFile:
        if line.strip() != "":
            data = line.strip().split(",")

            PlayerNames.append(data[0])
            BattingAverages.append(float(data[1]))

    PlayerFile.close()

    return PlayerNames, BattingAverages


def DisplayArrays(names, averages):
    print("Player Names and Batting Averages:")

    for index in range(len(names)):
        print(names[index], averages[index])


def SearchPlayer(names, averages, SearchName):
    for index in range(len(names)):
        if names[index] == SearchName:
            print(names[index], "Batting Average:", averages[index])
            return True
    print("Name Not Found")
    return False


def main():
    PlayerNames, BattingAverages = LoadPlayers()

    DisplayArrays(PlayerNames, BattingAverages)

    SearchAgain = "Y"

    while SearchAgain == "Y":
        SearchName = input("Enter a player's last name: ")

        SearchPlayer(PlayerNames, BattingAverages, SearchName)

        SearchAgain = input("Would you like to search again? (Y/N): ")


main()
