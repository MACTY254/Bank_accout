# This class holds data about an item in a retail store and has the data attributes: item, description,units in inventory, prce. The class has an __init__ method that initializes the data attributes and a __str__ method that returns a string representation of the object.
class RetailItem:
    def __init__(self, item, description, units, price):
        self.item = item
        self.description = description
        self.units = units
        self.price = price

    def __str__(self):
        return f"Item: {self.item}\nDescription: {self.description}\nUnits in Inventory: {self.units}\nPrice: ${self.price:.2f}"
    def get_item(self):
        return self.item
    def get_description(self):
        return self.description
    def get_units(self):
        return self.units
    def get_price(self):
        return self.price
# This is a class CashRegister that is able to keep internally a list of RetailItem objects. It has the following methods:purchase_item, get_total,  show_items and clear. The purchase_item method takes a RetailItem object as an argument and adds it to the list of items. The get_total method calculates and returns the total price of all items in the list. The clear method clears the list of items.
class CashRegister:
    def __init__(self):
        self.items = []
    def purchase_item(self, item):
        self.items.append(item)
    def get_total(self):
        total = 0
        for item in self.items:
            total += item.get_price()
        return total
    def show_items(self):
        for item in self.items:
            print(item)
            print()
    def clear(self):
        self.items.clear()
        
    