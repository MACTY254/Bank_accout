# This program creates three RetailItem objects and stores them.
from retail_item import RetailItem
from retail_item import CashRegister
def main():
    # Create three RetailItem objects
    item1 = RetailItem("Jacket", "Black leather jacket", 12, 59.95)
    item2 = RetailItem("Designer Jeans", "Blue designer jeans", 40, 34.95)
    item3 = RetailItem("Shirt", "White shirt with a logo", 20, 24.95)

    # Store them in a list for easy access
    inventory = [item1, item2, item3]

    # Create a CashRegister object
    register = CashRegister()

    while True:
        print("\nAvailable items:")
        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item.description} - ${item.price:.2f} (Units left: {item.units})")

        print("4. Checkout")
        choice = input("Select an item to purchase (1-4): ")

        if choice == "1":
            register.purchase_item(item1)
        elif choice == "2":
            register.purchase_item(item2)
        elif choice == "3":
            register.purchase_item(item3)
        elif choice == "4":
            print("\n--- Checkout ---")
            register.show_items()
            print(f"Total Price: ${register.get_total():.2f}")
            break
        else:
            print("Invalid choice. Please try again.")
# Call the main function to run the program
if __name__ == "__main__":
    main()
