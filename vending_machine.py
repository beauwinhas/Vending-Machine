# PRODUCT INFORMATION
product_names = [
    "Coca Cola",
    "Mineral Water",
    "Potato Chips",
    "Chocolate",
    "Cookies",
    "Orange Juice",
    "Sandwich"
]

product_prices = [1.00, 0.50, 1.50, 1.25, 0.75, 1.75, 2.50]
product_stock = [10, 15, 8, 12, 10, 7, 5]

# SHOPPING CART
# Each position represents the quantity of a product.
cart = [0, 0, 0, 0, 0, 0, 0]

# FUNCTION 1: DISPLAY PRODUCTS
def display_products():

    print("\n========== AVAILABLE PRODUCTS ==========")
    print(f"{'ID':<5}{'Product':<20}{'Price':<12}{'Stock'}")
    print("-" * 50)

    for i in range(len(product_names)):

        print(
            f"{i + 1:<5}"
            f"{product_names[i]:<20}"
            f"${product_prices[i]:<11.2f}"
            f"{product_stock[i]}"
        )

    print("=" * 50)

# FUNCTION 2: ADD PRODUCTS TO CART
def add_to_cart(product_id):

    position = product_id - 1

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:

        print("Quantity must be greater than zero!")

    elif quantity + cart[position] > product_stock[position]:

        available = product_stock[position] - cart[position]

        print(f"Not enough stock! Only {available} available.")

    else:

        cart[position] = cart[position] + quantity

        print(
            f"Successfully added {quantity} "
            f"{product_names[position]}(s) to your cart!"
        )

# FUNCTION 3: CALCULATE TOTAL PRICE
def calculate_total():

    total = 0

    for i in range(len(cart)):

        total = total + (cart[i] * product_prices[i])

    return total

# FUNCTION 4: VIEW SHOPPING CART
def view_cart():

    print("\n========== YOUR SHOPPING CART ==========")

    empty = True

    for i in range(len(cart)):

        if cart[i] > 0:

            empty = False

            subtotal = cart[i] * product_prices[i]

            print(
                f"{product_names[i]:<20}"
                f"{cart[i]:<12}"
                f"${subtotal:.2f}"
            )

    if empty:

        print("Your shopping cart is empty!")

    else:

        print("-" * 50)
        print(f"TOTAL: ${calculate_total():.2f}")

    print("=" * 50)

# FUNCTION 6: UPDATE INVENTORY
def update_inventory():

    for i in range(len(cart)):

        product_stock[i] = product_stock[i] - cart[i]

# FUNCTION 7: DISPLAY RECEIPT
def display_receipt(payment, change):

    print("\n" + "=" * 45)
    print("              SMARTVEND RECEIPT")
    print("=" * 45)

    for i in range(len(cart)):

        if cart[i] > 0:

            subtotal = cart[i] * product_prices[i]

            print(
                f"{product_names[i]:<20}"
                f"x{cart[i]:<5}"
                f"${subtotal:.2f}"
            )

    print("-" * 45)

    print(f"{'Total:':<30} ${calculate_total():.2f}")
    print(f"{'Payment:':<30} ${payment:.2f}")
    print(f"{'Change:':<30} ${change:.2f}")

    print("=" * 45)
    print("Thank you for shopping with SmartVend!")
    print("=" * 45)

# FUNCTION 8: CHECKOUT AND PAYMENT
def checkout():

    total = calculate_total()

    if total == 0:

        print("\nYour shopping cart is empty!")

    else:

        view_cart()

        print("\n========== CHECKOUT ==========")
        print(f"Amount to pay: ${total:.2f}")
        print("Enter 0 to cancel checkout.")

        while True:

            payment = float(input("Enter payment amount ($): "))

            if payment < 0:

                print("Payment cannot be negative!")

            elif payment == 0:

                print("Checkout cancelled. Your cart is unchanged.")
                return

            elif payment < total:

                print(
                    f"Insufficient payment! "
                    f"You still need ${total - payment:.2f}."
                )

            else:

                change = payment - total

                # Update product stock
                update_inventory()

                # Display receipt
                display_receipt(payment, change)

                # Empty shopping cart
                for i in range(len(cart)):

                    cart[i] = 0

                return

# FUNCTION 9: VIEW INVENTORY
def view_inventory():

    print("\n========== INVENTORY STATUS ==========")

    for i in range(len(product_names)):

        print(
            f"{i + 1}. {product_names[i]:<20}"
            f"Remaining stock: {product_stock[i]}"
        )

    print("=" * 45)

# FUNCTION 10: SHOPPING MENU
def shopping_menu():

    print("\n========== WELCOME TO SMARTVEND ==========")

    display_products()

    while True:

        product_id = int(
            input("\nAnything else? Enter product ID (0 to checkout): ")
        )

        if product_id == 0:

            print("\nProceeding to checkout...")
            checkout()
            break

        elif product_id < 1 or product_id > len(product_names):

            print("Invalid product ID! Please try again.")

        else:

            add_to_cart(product_id)

# MAIN PROGRAM
def main():

    print("\n" + "=" * 45)
    print("          WELCOME TO SMARTVEND")
    print("       Choose whatever you want!")
    print("=" * 45)

    while True:

        print("\n============== MAIN MENU ==============")

        print("1. Start Shopping")
        print("2. View Inventory")
        print("3. Exit")

        print("=" * 40)

        choice = input("Please select an option (1-3): ")

        if choice == "1":

            shopping_menu()

        elif choice == "2":

            view_inventory()

        elif choice == "3":

            print("\nThank you for using SmartVend!")
            print("Have a wonderful day!")

            break

        else:

            print("Invalid selection! Please choose 1-3.")

if __name__ == "__main__":

    main()
