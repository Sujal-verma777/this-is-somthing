CATEGORIES = {
    '1': 'Electronics',
    '2': 'Clothing',
    '3': 'Home Appliances',
    '4': 'Books',
    '5': 'Food',
    '6': 'Toys',
    '7': 'Sports Equipment',
    '8': 'Beauty Products',
    '9': 'Automotive Parts',
    '10': 'Furniture',
    '11': 'Others',
}

users = {}          # {phone_number: password}
products_db = {}    # {category_number: [{"name": str, "price": float, "description": str}]}
cart = {}           # {product_name: quantity}


def print_categories():
    print("Categories:")
    for num, label in CATEGORIES.items():
        print(f"  {num}. {label}")


def select_valid_category(prompt):
    for attempt in range(3):
        category = input(prompt).strip()
        if category in CATEGORIES:
            return category
        if attempt < 2:
            print(f"Invalid category number: {category}. Please try again.")
        else:
            print(f"Invalid category number: {category}. Please try again later.")
    return None


def find_product(name):
    target = name.strip().lower()
    for items in products_db.values():
        for product in items:
            if product["name"].lower() == target:
                return product
    return None


def login_signup():
    print("\nWelcome to the login/signup page!")
    while True:
        choice = input("Do you want to (1) Login or (2) Signup? ").strip()

        if choice == '1':
            phone = input("Enter your phone number: ").strip()
            password = input("Enter your password: ")
            if users.get(phone) == password:
                print(f"Login successful! Welcome back, {phone}.")
                return phone
            print("Invalid phone number or password.")
            retry = input("Do you want to try again? (yes/no): ").strip().lower()
            if retry != 'yes':
                return None

        elif choice == '2':
            new_phone = input("Choose a phone number: ").strip()
            if not new_phone:
                print("Phone number cannot be empty.")
                continue
            if new_phone in users:
                print("This phone number is already registered. Please log in instead.")
                continue
            new_password = input("Choose a password: ")
            if not new_password:
                print("Password cannot be empty.")
                continue
            users[new_phone] = new_password
            print(f"Signup successful! Account created for {new_phone}.")
            return new_phone

        else:
            print("Invalid choice. Please enter 1 for Login or 2 for Signup.")


def salesman_page():
    print("\nWelcome to the Salesman page!")
    state = input("Please enter your state: ").strip()
    district = input("Please enter your district: ").strip()
    print(f"Thank you for providing your location details ({district}, {state}).")
    category_selection()


def category_selection():
    while True:
        print("\nSelect category of your product:")
        print_categories()

        category = select_valid_category("Please select a category NUMBER for your product: ")
        if category is None:
            break

        print(f"Thank you for selecting category: {CATEGORIES[category]}")
        name = input("Please enter the name of your product: ").strip()
        if not name:
            print("Product name cannot be empty.")
            continue

        while True:
            price_input = input("Please enter the price of your product: ").strip()
            try:
                price = float(price_input)
                if price < 0:
                    print("Price cannot be negative. Please try again.")
                    continue
                break
            except ValueError:
                print("Invalid price. Please enter a numeric value.")

        description = input("Please enter a description for your product: ").strip()
        product = {
            "name": name,
            "price": price,
            "description": description,
        }
        products_db.setdefault(category, []).append(product)
        print(f"Product '{name}' added successfully under {CATEGORIES[category]}!")

        while True:
            add_more = input("Do you want to add another product? (yes/no): ").strip().lower()
            if add_more in ('yes', 'no'):
                break
            print("Invalid input. Please enter 'yes' or 'no'.")

        if add_more == 'no':
            print("Thank you for adding your products!")
            break


def customer_page():
    print("\nWelcome to the Customer page!")
    if not products_db:
        print("No products are available yet. Please check back after a salesman adds products.")
        return

    print("Here are the products available for purchase:")
    while True:
        choice = input("Do you want to see products by category? (yes/no): ").strip().lower()
        if choice in ('yes', 'no'):
            break
        print("Invalid input. Please enter 'yes' or 'no'.")

    found_any = False
    if choice == 'yes':
        print_categories()
        ask_category = select_valid_category("Please enter the category number you want to see: ")
        if ask_category is None:
            return

        print(f"\nProducts in category {CATEGORIES[ask_category]}:")
        items = products_db.get(ask_category, [])
        if not items:
            print("  No products found in this category.")
        else:
            found_any = True
            for product in items:
                print(f"- {product['name']}: ${product['price']:.2f}")
                print(f"  Description: {product['description']}")
                print("----------------------------------------------------")
    else:
        print("\nHere are all the products available for purchase:")
        for category, items in products_db.items():
            if not items:
                continue
            found_any = True
            print(f"\nCategory {category} ({CATEGORIES[category]}):")
            for product in items:
                print(f"- {product['name']}: ${product['price']:.2f}")
                print(f"  Description: {product['description']}")
                print("----------------------------------------------------")

    if not found_any:
        return

    while True:
        want_to_add = input("Do you want to add any product to your cart? (yes/no): ").strip().lower()
        if want_to_add == 'yes':
            add_to_cart()
            break
        elif want_to_add == 'no':
            print("Thank you for visiting our store!")
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")


def add_to_cart():
    while True:
        item = input(
            "Please enter the name of the product you want to add to your cart (or type 'done' to finish): "
        ).strip()
        if item.lower() == 'done':
            print("Thank you for adding items to your cart!")
            break

        product = find_product(item)
        if product is None:
            print(f"Product '{item}' was not found. Please enter an exact product name from the list.")
            continue

        product_name = product["name"]
        cart[product_name] = cart.get(product_name, 0) + 1
        print(f"{product_name} has been added to your cart. Current cart: {cart}")

    bill()


def bill():
    if not cart:
        print("Your cart is empty.")
        return

    print("\nProducts you have added to your cart are mentioned below:")
    for item, quantity in cart.items():
        product = find_product(item)
        unit_price = product["price"] if product else 0.0
        print(f"- {item}: {quantity} x ${unit_price:.2f} = ${quantity * unit_price:.2f}")

    while True:
        confirm_all_item = input("Confirm all items? (yes/no): ").strip().lower()
        if confirm_all_item == 'yes':
            print("Thank you for your purchase! Proceeding to checkout.")
            checkout()
            break
        elif confirm_all_item == 'no':
            print("Please review your cart and add more items (or type 'done' to finish).")
            add_to_cart()
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")


def checkout():
    total_price = 0.0
    for item, quantity in cart.items():
        product = find_product(item)
        if product is not None:
            total_price += quantity * product["price"]
    print(f"Your total price is: ${total_price:.2f}")
    print("Your order has been confirmed!")
    cart.clear()


def main():
    print("Welcome to the Pure Python Store!")
    current_user = None

    while True:
        if current_user is None:
            print("\n1. Login / Signup")
            print("2. Exit")
            choice = input("Choose an option: ").strip()
            if choice == '1':
                current_user = login_signup()
            elif choice == '2':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1 or 2.")
        else:
            print(f"\nLogged in as: {current_user}")
            print("1. Salesman Page (Add Products)")
            print("2. Customer Page (Browse & Buy)")
            print("3. Logout")
            print("4. Exit")
            choice = input("Choose an option: ").strip()
            if choice == '1':
                salesman_page()
            elif choice == '2':
                customer_page()
            elif choice == '3':
                current_user = None
                print("You have been logged out.")
            elif choice == '4':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
