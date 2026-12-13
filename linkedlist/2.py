# This is its solution

# Create a Python program for an online shopping order system



# Create a Python program for an online shopping order system

import threading
import time

class Order:
    def __init__(self, oid, product, quantity, stock):
        self.oid = oid
        self.product = product
        self.quantity = quantity
        self.stock = stock
        self.order_success = False
        self.lock = threading.Lock()

    def place_order(self):
        if self.oid <= 0:
            raise ValueError("Invalid order ID!")

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than 0!")

        if self.quantity > self.stock:
            raise ValueError("Order quantity exceeds available stock!")

        print("\nOrder placed successfully!")
        self.order_success = True

    def update_stock(self):
        self.lock.acquire()

        try:
            if self.order_success:
                self.stock = self.stock - self.quantity
                print("\nStock updated successfully")

        finally:
            self.lock.release()

    def display_order(self):
        print("\n-----Order Details----")
        print("Order ID: ", self.oid)
        print("Product Name: ", self.product)
        print("Quantity: ", self.quantity)
        print("Available Stock: ", self.stock)


def order_process(order):
    try:
        print("\nOrder Processing started....")
        time.sleep(1)
        order.place_order()

    except ValueError as e:
        print("Error: ", e)


def stock_update(order):
    print("\nStock updation started")

    if order.order_success:
        order.update_stock()
    else:
        print("stock not updated as order failed")


try:
    oid = int(input("enter order ID: "))
    product = input("enter product name: ")
    quantity = int(input("enter quantity: "))
    stock = int(input("enter available stock: "))

    if stock < 0:
        raise ValueError("stock cannot be negative")

    obj = Order(oid, product, quantity, stock)

    t1 = threading.Thread(target=order_process, args=(obj,))
    t2 = threading.Thread(target=stock_update, args=(obj,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    obj.display_order()

except ValueError as e:
    print("input Error: ", e)


'''
explanation:
The functions order_process() and stcok_update() are not member functions of class Order. They are independent functions because the indentation of their title is from left of screen and other functions have their indentation to the right of the title of the class Order definition.

The try and except blocks directly belong to main program. This is because their indentation is from left of screen. When we run this program first the statements inside try block will automatically be executed.

raise is keyword in Python for manually generating exception. The raise statement will generate the exception of type ValueError if condition stock<0 is true, and then remaining statements inside try block are skipped and control directly goes to except block where exception is caught and handled. 


Lock is predefined class in threading module for assigning lock to an object so that only 1 thread at a time can access it
'''