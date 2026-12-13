#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""


class Car:
    def __init__(self, make, model, stickerPrice):
        self.make = make
        self.model = model
        self.stickerPrice = stickerPrice

    def GetMake(self):
        return self.make

    def GetModel(self):
        return self.model

    def GetStickerPrice(self):
        return self.stickerPrice

    def DiscountPrice(self):
        Price = self.stickerPrice * 0.90
        return Price


class Sportcar(Car):
    def __init__(self, make, model, stickerPrice):
        super().__init__(make, model, stickerPrice)

        self.WheelsOption = "N"
        self.EngineOption = "N"
        self.InteriorOption = "N"

    def SportWheels(self, Option):
        self.WheelsOption = Option

    def SportEngine(self, Option):
        self.EngineOption = Option

    def SportInterior(self, Option):
        self.InteriorOption = Option

    def UpdatedPrice(self):
        Price = self.DiscountPrice()

        if self.WheelsOption == "Y":
            Price = Price + 1000

        if self.EngineOption == "Y":
            Price = Price + 3000

        if self.InteriorOption == "Y":
            Price = Price + 2000

        return Price



car_1 = Car("Toyota", "Camry", 30000)
car_2 = Car("Honda", "Civic", 28000)


sport_1 = Sportcar("Ford", "Mustang", 45000)
sport_2 = Sportcar("Chevrolet", "Camaro", 50000)



print("Car:", car_1.GetMake(), car_1.GetModel())
print("Sticker Price:", car_1.GetStickerPrice())
print("Discount Price:", car_1.DiscountPrice())

print()

print("Car:", car_2.GetMake(), car_2.GetModel())
print("Sticker Price:", car_2.GetStickerPrice())
print("Discount Price:", car_2.DiscountPrice())

print()



OptionCombinations = [
    ["N", "N", "N"],
    ["Y", "N", "N"],
    ["N", "Y", "N"],
    ["N", "N", "Y"],
    ["Y", "Y", "N"],
    ["Y", "N", "Y"],
    ["N", "Y", "Y"],
    ["Y", "Y", "Y"]
]

for Sport in [sport_1, sport_2]:

    print("Sportcar:", Sport.GetMake(), Sport.GetModel())
    print("Sticker Price:", Sport.GetStickerPrice())
    print("Discount Price:", Sport.DiscountPrice())

    for Options in OptionCombinations:
        Sport.SportWheels(Options[0])
        Sport.SportEngine(Options[1])
        Sport.SportInterior(Options[2])

        print("SportWheels:", Sport.WheelsOption,
              "| SportEngine:", Sport.EngineOption,
              "| SportInterior:", Sport.InteriorOption,
              "| Updated Price:", Sport.UpdatedPrice())

    print()
