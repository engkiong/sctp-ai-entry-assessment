# Question 2 - Arrays and Loops
# Topic: Inventory Tracker
#
# Task 1:
# Declare an empty list called inventory to store item names as strings.

# Add your code here
inventory = []

# Task 2:
# Write a function called addItem(itemName) that adds the given item to the
# inventory list. If the item already exists, print a message instead of adding it.
# Example message: "Mouse is already in inventory."

# Assume the inventory in task 1 is part of the codes in task 2

def addItem(itemName):
    if itemName in inventory:
        print(f"{itemName} is already in inventory.")
    else:
        inventory.append(itemName)

# Task 3:
# Write a function called listInventory() that prints all items in the inventory.
# If the inventory is empty, print: "Inventory is empty."

def listInventory():
    if len(inventory) == 0:
        print("Inventory is empty.")
    else:
        for item in inventory:
            print(item)


# Task 4:
# Call the functions in this order and observe the output:
addItem("Laptop")
addItem("Mouse")
addItem("Keyboard")
addItem("Mouse")   # Should trigger duplicate warning
listInventory()

# Expected output:
# Mouse is already in inventory.
# Inventory: ['Laptop', 'Mouse', 'Keyboard']

# Corresponding ouput as follows after running the codes
#PS C:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python>  & 'c:\python314\python.exe' 'c:\Users\IT_en\.vscode\extensions\ms-python.debugpy-2025.18.0\bundled\libs\debugpy\launcher' '60096' '--' 'c:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python\q2_python.py' 
#Mouse is already in inventory.
#Laptop
#Mouse
#Keyboard