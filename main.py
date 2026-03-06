#Declaration of variable

name = ""

price = 0.0

amount = 0

number = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]

print("Hello user welcome to my software of inventory! :)")
print("""""")

#User data

#Name
while True:
    name = input("Enter your name: ")
    if name in number:
        print("Please enter a valid name (only letters).")
    else:
        break

print("""""")

#Price
while True:
    try:
        price = float(input("Enter the price: "))
        break
    except ValueError:
        print("Error: Enter a correct number. Try again.")

print("""""")

#Amount
while True:
    try:
        amount = int(input("Enter an amount: "))
        break
    except ValueError:
        print("Error: Enter a correct number. Try again.")

print("""""")

#Taks 2 - Entrance of data

