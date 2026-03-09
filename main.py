#Declaration of variable

name = ""

price = 0.0

amount = 0

number = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]

#User welcome
print("Hello user welcome to my software of inventory! :)")
print("""""")

#User data
#Taks 2 - Entrance of data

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

#Task 3 - Final cost

final_cost = price * amount

#Task 4 - Show result of consol

print(f"The name of product is: {name}.")
print(f"The price of product is: {price}.")
print(f"The amount of product is: {amount}.")
print(f"The final cost of product is {final_cost}.")

#Software information

# The software allows save a product with name, price and amount. In the end in software calculate the total cost of product.
