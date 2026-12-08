# Q1. Create Room class with constructor (5): Room No, Guest Name, Rent
# Q2. Create object and display details (5)

# Moderate (25 Marks)
# Q3. Implement Getter and Setter for Rent (5)
# Q4. Calculate Bill using methods (5)
# Q5. Create Hotel container class to store multiple rooms (5)
# Q6. Handle invalid rent using Exception Handling (5)
# Q7. Use datetime module to store booking date (5)

# Difficult (15 Marks)
# Q8. Create bill.py module and import it (5)
# Q9. Implement Room and DeluxeRoom inheritance and override bill calculation method (5)
# Q10. Create thread for report generation using sleep() and join() (5)
import datetime
import time
import threading
import bill
class rooms:
    def __init__(self, guest_name, rent):
        self.guest_name = guest_name
        self.set_rent(rent)
        self.booking = datetime.date.today()

    def get_rent(self):
        return self._rent 

    def set_rent(self, value):
        if value < 0:
            raise ValueError("Invalide value")
        self._rent = value      

    def calculate_bill(self):
        return bill.calculate_bill(self.get_rent())        

    def display(self):
        print(self.guest_name, self.get_rent(), self.calculate_bill())

class DeluxeRoom(rooms):
    def calculate_bill(self):
            return bill.calculate_bill(self.get_rent()) + 1000 #service charges      
    
    
class hotel:
    def __init__(self, hotel_name):
        self.hotel_name = hotel_name
        self.rooms = []

    def add_rooms(self, r):
        self.rooms.append(r)

    def display_rooms(self):
        for i in self.rooms:
            i.display()

def report(h):
    print("generating report")
    time.sleep(2)
    for i in h.rooms:
        print(i.guest_name)

hot = hotel("anandi hotel")

r1 = rooms("prerana", 10000)
r2 = rooms("yash", 20000)

hot.add_rooms(r1)
hot.add_rooms(r2)

try:
    r3 = rooms("supriya", -10000)
    hot.add_rooms
except ValueError as e:
    print("Error:", e)

hot.display_rooms()

t = threading.Thread(target=report, args=(hot,))
t.start()
t.join()