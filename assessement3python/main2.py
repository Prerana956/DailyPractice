import re
from delivery import delivery_charges

#Validate a 10-digit mobile number starting with 6 to 9. (3)
def is_valid_mno(mob_no):
    pattern = r"[6-9]\{9}"
    return re.fullmatch(pattern,mob_no) is not None

class OutOfStockError(Exception):
    pass

class FoodItem:
    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.__stock = stock

    def order(self,quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if quantity > self.__stock:
            raise OutOfStockError("not enough stock")
        self.__stock -= quantity

item = FoodItem("pizza",150,10)
try:
    mob_no = input("enter mobile no:")
    if not  is_valid_mno(mob_no):
        raise ValueError("invalid input")

    qty=int(input("enter quantity:"))
    km = float(input("distance in km:"))    
    amount = item.order(qty)
    charge = delivery_charges(km)
    

except ValueError as e:
    print("invalid input:",e)

except OutOfStockError as e:
    print("sorry",e)

else:
    print("tatal amount:",charge+amount)
finally:
    print("thank you")