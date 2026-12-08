
# ==========================================
# SMART INVENTORY MANAGEMENT SYSTEM
# Python List + Tuple + Set Project
# ==========================================

products = []
categories = set()

# Menu
while True:

    print("\n" + "=" * 45)
    print("       SMART INVENTORY MANAGEMENT")
    print("=" * 45)

    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Delete Product")
    print("5. Show Categories")
    print("6. Dashboard")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # ADD PRODUCT
    if choice == "1":

        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        category = input("Enter category: ").title()

        # Tuple: fixed product information
        product = (name, price, quantity, category)

        # List: stores all products
        products.append(product)

        # Set: stores unique categories
        categories.add(category)

        print("\nProduct added successfully!")

    # VIEW PRODUCTS
    elif choice == "2":

        print("\n----- ALL PRODUCTS -----")

        if len(products) == 0:
            print("No products available.")

        else:
            for i, product in enumerate(products, start=1):

                print(f"\nProduct {i}")
                print("Name:", product[0])
                print("Price: ₹", product[1])
                print("Quantity:", product[2])
                print("Category:", product[3])

    # SEARCH PRODUCT
    elif choice == "3":

        search = input("Enter product name: ").lower()

        found = False

        for product in products:

            if search in product[0].lower():

                print("\nProduct Found!")
                print("Details:", product)
                found = True

        if not found:
            print("Product not found.")

    # DELETE PRODUCT
    elif choice == "4":

        name = input("Enter product name to delete: ").lower()

        for product in products:

            if product[0].lower() == name:

                products.remove(product)
                print("Product deleted successfully!")
                break

        else:
            print("Product not found.")

    # SHOW CATEGORIES
    elif choice == "5":

        print("\n----- UNIQUE CATEGORIES -----")

        for category in sorted(categories):
            print(category)

    # DASHBOARD
    elif choice == "6":

        print("\n========== DASHBOARD ==========")

        print("Total Products:", len(products))

        total_stock = sum(p[2] for p in products)

        print("Total Stock:", total_stock)

        print("Unique Categories:", len(categories))

        print("Categories:", categories)

        total_value = sum(p[1] * p[2] for p in products)

        print("Total Inventory Value: ₹", total_value)

    # EXIT
    elif choice == "7":

        print("\nThank you for using Smart Inventory!")
        break

    else:
        print("Invalid choice! Try again.")
