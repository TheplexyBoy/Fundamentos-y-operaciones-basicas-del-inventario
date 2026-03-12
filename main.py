#Welcome

print("Hello user welcome to my software of inventory! :) \n")

#Request user name

name_product = input("Enter product name: ")

#Validate and request the product price

while True:
    try:
        price = float(input("Enter product price: "))
        break
    except ValueError:
        print("Error: Has to valid number for product price.")
    
#Validate and request product quantity

while True:
    try:
        quantity = int(input("Enter product quantity: "))
        break
    except ValueError:
        print("Error: Has to valid number whole for product quantity.")

#Calculate product total cost
total_cost = price * quantity

#Show result in console
print("\n------- Inventory summary -------")
print(f"Product: {name_product} | Price: {price} | Quantity: {quantity} | Total: {total_cost}")

#This program register a product entering the name,
#Price and quantity. After calculate the total multiplying,
#the final price by quantity and show the console information.
