# Q1. Create Item class with constructor (5): Item ID, Name, Price, Quantity
# Q2. Create object and display details (5)

# Moderate (25 Marks)
# Q3. Implement Getter and Setter for Quantity (5)
# Q4. Implement add stock and remove stock methods (5)
# Q5. Create Inventory container class to store multiple items (5)
# Q6. Handle invalid quantity using Exception Handling (5)
# Q7. Use datetime module to store the date the item was added (5)

# Difficult (15 Marks)
# Q8. Create stock.py module and import it (5)
# Q9. Implement Item and PerishableItem inheritance and override value calculation method (5)
# Q10. Create thread for report generation using sleep() and join() (5)

     

import datetime
import time
import threading
import stock


# Q1 + Q2 + Q3 + Q4 + Q6 + Q7
class Item:
    def __init__(self, item_id, name, price, quantity):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.set_quantity(quantity)                  # runs the check
        self.added_on = datetime.date.today()        # Q7

    # Q3 getter and setter
    def get_quantity(self):
        return self._quantity

    def set_quantity(self, value):
        if value < 0:
            raise ValueError("Invalid quantity")     # Q6
        self._quantity = value

    # Q4 add and remove stock
    def add_stock(self, n):
        self.set_quantity(self.get_quantity() + n)

    def remove_stock(self, n):
        if n > self.get_quantity():
            print("Not enough stock")
        else:
            self.set_quantity(self.get_quantity() - n)

    # Q8: uses the stock module
    def calculate_value(self):
        return stock.calculate_value(self.price, self.get_quantity())

    # Q2
    def display(self):
        print(self.item_id, self.name, self.get_quantity(), self.calculate_value(), self.added_on)


# Q9: inheritance + override
class PerishableItem(Item):
    def calculate_value(self):
        value = stock.calculate_value(self.price, self.get_quantity())
        return value - value * 10 / 100              # 10% less, goods can spoil


# Q5: container class
class Inventory:
    def __init__(self, inventory_name):
        self.inventory_name = inventory_name
        self.items = []

    def add_item(self, i):
        self.items.append(i)

    def display_item(self):
        for i in self.items:
            i.display()


# Q10: report in a thread
def report(h):
    print("Generating report...")
    time.sleep(2)
    for i in h.items:
        print(i.item_id, i.name, i.get_quantity(), i.calculate_value())
    print("Report is ready!")


# ---------- main program ----------
inv = Inventory("Main Store")

i1 = Item(1, "Pen", 10, 100)
i2 = PerishableItem(2, "Milk", 50, 20)
inv.add_item(i1)
inv.add_item(i2)

# Q6: invalid quantity demo
try:
    i3 = Item(3, "Bad Item", 10, -5)
    inv.add_item(i3)
except ValueError as e:
    print("Error:", e)

i1.add_stock(50)         # 100 -> 150
i1.remove_stock(500)     # Not enough stock
i1.remove_stock(30)      # 150 -> 120

inv.display_item()

t = threading.Thread(target=report, args=(inv,))
t.start()
t.join()
