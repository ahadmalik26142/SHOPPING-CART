cart = {}

def add_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    if name in cart:
        cart[name]["quantity"] = cart[name]["quantity"] + quantity
    else:
        cart[name] = {
            "quantity": quantity,
            "price": price
        }

    print(f"Product '{name}' added to cart.")


def show_cart():
    if cart == {}:
        print("Your cart is empty.")

    else:
        print("\n----------------------------------------")
        print("             SHOPPING CART              ")
        print("----------------------------------------")

        for name in cart:
            total = cart[name]["price"] * cart[name]["quantity"]

            print("----------------------------------------")
            print("Product Name:", name)
            print("Price: Rs.", cart[name]["price"])
            print("Quantity:", cart[name]["quantity"])
            print("Total: Rs.", total)

        print("----------------------------------------")


def remove_product():
    if cart == {}:
        print("Your cart is empty.")

    else:
        show_cart()
        name = input("Enter product name to remove: ")

        if name in cart:
            del cart[name]
            print(f"Product '{name}' removed from cart.")
        else:
            print("Product not found in cart.")


def calculate_bill():
    if cart == {}:
        print("Your cart is empty.")

    else:
        total = 0

        for name in cart:
            total = total + (cart[name]["price"] * cart[name]["quantity"])

        print("\n----------------------------------------")
        print("               FINAL BILL               ")
        print("----------------------------------------")
        print("Total Bill: Rs.", total)
        print("----------------------------------------")


def clear_cart():
    cart.clear()
    print("Cart cleared.")


while True:

    print("\n----------------------------------------")
    print("             SHOPPING CART              ")
    print("----------------------------------------")

    print("1. Add Product")
    print("2. Show Cart")
    print("3. Remove Product")
    print("4. Calculate Bill")
    print("5. Clear Cart")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_product()

    elif choice == 2:
        show_cart()

    elif choice == 3:
        remove_product()

    elif choice == 4:
        calculate_bill()

    elif choice == 5:
        clear_cart()

    elif choice == 6:
        print("Thank you for shopping! Have a great day.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
