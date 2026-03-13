from src.cart import Product, ShoppingCart, NoDiscount, PercentageDiscount

products = {
    "1": Product("1", "Laptop", 1000),
    "2": Product("2", "Mouse", 50),
    "3": Product("3", "Keyboard", 120)
}

choice = input("Choose pricing strategy (1 = No Discount, 2 = 10% Discount): ")

if choice == "2":
    cart = ShoppingCart(PercentageDiscount(10))
else:
    cart = ShoppingCart(NoDiscount())

while True:

    print("\n1 Add Product")
    print("2 Remove Product")
    print("3 Show Receipt")
    print("4 Exit")

    option = input("Select option: ")

    if option == "1":

        sku = input("Enter product id (1-3): ")
        qty = int(input("Quantity: "))

        if sku in products:
            cart.add(products[sku], qty)

    elif option == "2":

        sku = input("Enter sku to remove: ")

        try:
            cart.remove(sku)
        except KeyError:
            print("Item not in cart")

    elif option == "3":

        for line in cart.receipt_lines():
            print(line)

    elif option == "4":
        break