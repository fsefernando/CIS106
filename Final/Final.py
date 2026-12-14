#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

@author: egg
"""

# LoadInventory: opens the saved file and loads the components into Inventory.
def LoadInventory():
    Inventory = []

    try:
        File = open("Inventory.txt", "r")
        Lines = File.readlines()
        File.close()

        Component = {}

        for Line in Lines:
            Line = Line.strip()

            if Line == "" or Line.startswith("---"):
                continue

            Data = Line.split(": ", 1)

            if len(Data) == 2:
                if Data[0] == "Component Name":
                    Component["Name"] = Data[1]
                elif Data[0] == "Component Type":
                    Component["Type"] = Data[1]
                elif Data[0] == "Quantity":
                    Component["Quantity"] = Data[1]
                elif Data[0] == "Storage Location":
                    Component["Location"] = Data[1]

                    if len(Component) == 4:
                        try:
                            Component["Quantity"] = int(Component["Quantity"])
                            Inventory.append(Component)
                        except ValueError:
                            pass

                    Component = {}

    except FileNotFoundError:
        # The file will be created when the inventory is first saved.
        pass

    return Inventory


# Menu: shows the 6 options and enters the user choice.
def Menu():
    print("\nELECTRONICS PARTS INVENTORY")
    print("---------------------------")
    print("1. Add Component")
    print("2. View Inventory")
    print("3. Find Component")
    print("4. Delete Component")
    print("5. Save Inventory")
    print("6. Exit")

    Choice = input("\nSelect a choice: ")
    return Choice


# AddComponent: asks the user for component information (type, quantity, storage location) and stores it in Inventory.
def AddComponent(Inventory):
    print("\nADD COMPONENT")
    print("-------------")

    Name = input("Component name: ").strip()
    if Name == "":
        print("Component name cannot be empty.")
        return

    # Check if a component with the same name is already stored.
    for Component in Inventory:
        if Component["Name"].lower() == Name.lower():
            print("A component with that name is already in the inventory.")
            return

    ComponentType = input("Component type: ").strip()
    if ComponentType == "":
        print("Component type cannot be empty.")
        return

    while True:
        QuantityInput = input("Quantity: ")
        try:
            Quantity = int(QuantityInput)
            if Quantity < 0:
                print("Please enter zero or a positive whole number.")
            else:
                break
        except ValueError:
            print("Please enter a whole number for the quantity.")

    Location = input("Storage location: ").strip()
    if Location == "":
        print("Storage location cannot be empty.")
        return

    NewComponent = {
        "Name": Name,
        "Type": ComponentType,
        "Quantity": Quantity,
        "Location": Location
    }

    Inventory.append(NewComponent)
    print(Name + " was added to the inventory.")
    SaveInventory(Inventory)


# ViewInventory: displays all components and their information.
def ViewInventory(Inventory):
    print("\nCURRENT INVENTORY")
    print("-----------------")

    if len(Inventory) == 0:
        print("The inventory is empty.")
    else:
        for Component in Inventory:
            print("Component: " + Component["Name"])
            print("Type: " + Component["Type"])
            print("Quantity: " + str(Component["Quantity"]))
            print("Storage location: " + Component["Location"])
            print("---------------------------")
# FindComponent: searches inventory for a component by its name. (Also displays location, and type)
def FindComponent(Inventory):
    print("\nFIND COMPONENT")
    print("--------------")

    SearchName = input("Enter component name to search for: ").strip()

    for Component in Inventory:
        if Component["Name"].lower() == SearchName.lower():
            print("\nComponent found")
            print("Name: " + Component["Name"])
            print("Type: " + Component["Type"])
            print("Quantity: " + str(Component["Quantity"]))
            print("Storage location: " + Component["Location"])
            return

    print("Sorry, " + SearchName + " was not found in the inventory.")


# DeleteComponent: removes desired quantity or all if entered.
def DeleteComponent(Inventory):
    print("\nREMOVE COMPONENT")
    print("----------------")

    DeleteName = input("Enter component name: ").strip()

    for Component in Inventory:
        if Component["Name"].lower() == DeleteName.lower():

            print("Current quantity: " + str(Component["Quantity"]))

            RemoveAmount = input("Enter quantity to remove or type ALL: ").strip()

            if RemoveAmount.lower() == "all":
                Inventory.remove(Component)
                print(DeleteName + " was completely removed.")
                SaveInventory(Inventory)
                return

            try:
                QuantityToRemove = int(RemoveAmount)

                if QuantityToRemove <= 0:
                    print("Please enter a positive whole number.")
                elif QuantityToRemove > Component["Quantity"]:
                    print("You cannot remove more than the current quantity.")
                else:
                    Component["Quantity"] -= QuantityToRemove

                    if Component["Quantity"] == 0:
                        Inventory.remove(Component)
                        print(DeleteName + " was completely removed.")
                    else:
                        print("Quantity successfully updated.")
                        print("Remaining quantity: " +
                              str(Component["Quantity"]))

                    SaveInventory(Inventory)

            except ValueError:
                print("Please enter a whole number or ALL.")

            return

    print("Sorry, " + DeleteName + " was not found in the inventory.")


# SaveInventory: writes all current components to Inventory.txt.
def SaveInventory(Inventory):
    File = open("Inventory.txt", "w")

    for Component in Inventory:
        File.write("Component Name: " + Component["Name"] + "\n")
        File.write("Component Type: " + Component["Type"] + "\n")
        File.write("Quantity: " + str(Component["Quantity"]) + "\n")
        File.write("Storage Location: " + Component["Location"] + "\n")
        File.write("------------------------------\n\n")
       


    File.close()
    print("Inventory saved to Inventory.txt.")


# Main loads the inventory and controls the application menu.
def Main():
    Inventory = LoadInventory()
    Running = True

    while Running:
        Choice = Menu()

        if Choice == "1":
            AddComponent(Inventory)
        elif Choice == "2":
            ViewInventory(Inventory)
        elif Choice == "3":
            FindComponent(Inventory)
        elif Choice == "4":
            DeleteComponent(Inventory)
        elif Choice == "5":
            SaveInventory(Inventory)
        elif Choice == "6":
            SaveInventory(Inventory)
            print("\n Inventory saved. goodbye!")
            Running = False
        else:
            print("Invalid choice. Please select a number from 1 through 6.")


# Start the application by calling Main.
Main()