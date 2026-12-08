'''
Polymorphism Python Pgm1:
'''
class Vehicle:
   def __init__(self):
       print("vehicle object is getting created")

   def run(self):
      print("vehicle is running")

   def stop(self):
      print("vehicle is stopping")

   def start(self):
      print("vehicle is starting")


class Bike(Vehicle):
   def __init__(self):
         print("bike object is getting created")

   def run(self):
       print("bike is running")

   def stop(self):
       print("bike is stopping")

   def start(self):
        print("bike is starting")


class Car(Vehicle):
   def __init__(self):
          print("car object is getting created")

   def run(self):
        print("car is running")

   def stop(self):
        print("car is stopping")

   def start(self):
        print("car is starting")


def display_vehicle(v):
   v.start()
   v.stop()
   v.run()

v1=Vehicle()
b1=Bike()
c1=Car()
list1=[v1,b1,c1]

for m in list1:
   display_vehicle(m)

'''
explanation:
here each time for each loop runs a new element in list1 is automatically accessed and passed into parameter v of display_vehcile(). The start(),stop(),run() functions are called of that class type whose object is passed into parameter v of the display_vehciel(). This is called polymorphism means based on class type of object on which we have called functions, the member functions of that class are called. 
'''
