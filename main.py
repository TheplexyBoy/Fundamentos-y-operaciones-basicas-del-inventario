# Inventory system using lists, dictionaries and functions

# List where all products will be stored
inventory = []


# Function to add a new product
def add_product():
    name = input("Enter product name: ")

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
    except:
        print("Invalid input. Please enter numbers for price and quantity.\n")
        return

    # Create product as a dictionary
    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    # Add product to inventory list
    inventory.append(product)

    print("Product added successfully!\n")


# Function to show all products
def show_inventory():
    # Check if inventory is empty
    if len(inventory) == 0:
        print("Inventory is empty.\n")
    else:
        print("\n--- Inventory ---")
        for item in inventory:
            print(f"Product: {item['name']} | Price: {item['price']} | Quantity: {item['quantity']}")
        print()


# Function to calculate statistics
def calculate_statistics():
    if len(inventory) == 0:
        print("No data to calculate.\n")
        return

    total_value = 0
    total_products = 0

    # Loop through inventory
    for item in inventory:
        total_value += item["price"] * item["quantity"]
        total_products += item["quantity"]

    print("\n--- Statistics ---")
    print("Total inventory value:", total_value)
    print("Total number of products:", total_products)
    print()


# Main menu function
def menu():
    option = ""

    # Loop until user chooses to exit
    while option != "4":
        option = input("""
=== INVENTORY SYSTEM ===

1. Add product
2. Show inventory
3. Calculate statistics
4. Exit

Choose an option: """)

        # Conditional logic
        if option == "1":
            add_product()
        elif option == "2":
            show_inventory()
        elif option == "3":
            calculate_statistics()
        elif option == "4":
            print("Exiting program...")
        else:
            print("Invalid option. Try again.\n")


# Run the program
menu()
