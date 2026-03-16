
# =====================================
# Simple Inventory Management System
# =====================================

inventory = {}

while True:
    print("\n===== INVENTORY MENU =====")
    print("1. Add New Product")
    print("2. Update Product Stock")
    print("3. View All Products")
    print("4. Remove Product")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add product
    if choice == "1":
        product = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        inventory[product] = quantity
        print(f"{product} added successfully!")

    # Update stock
    elif choice == "2":
        product = input("Enter product name to update: ")
        if product in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[product] = quantity
            print("Stock updated successfully!")
        else:
            print("Product does not exist in inventory.")

    # View products
    elif choice == "3":
        if inventory:
            print("\n----- Inventory List -----")
            for product, quantity in inventory.items():
                print(f"{product} : {quantity}")
        else:
            print("Inventory is empty.")

    # Remove product
    elif choice == "4":
        product = input("Enter product name to remove: ")
        if product in inventory:
            del inventory[product]
            print("Product removed successfully!")
        else:
            print("Product does not exist.")

    # Exit
    elif choice == "5":
        print("Exiting Inventory System...")
        break

    else:
        print("Invalid choice. Please try again.")
