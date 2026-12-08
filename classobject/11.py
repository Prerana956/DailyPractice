'''
Destructor:
1. Destructor is special member function of class. Its name is __del__()
2. It is automatically called when object of class is getting destroyed. 
3. The destructor is called in same order as constructor. 

static members:
class A:
   n=0
   def __init__(self):
      self.__a=eval(input("enter value of a:"))
      (A.n)=(A.n)+1

   def display(self):
       print("the value of a is",self.__a)

   @staticmethod....decorator
   def showcnt():
      print("the no. of objects created is",A.n)

a1=A()
a2=A()
a3=A()
RAM memory:
a1	a2	a3
a	a	a

        n
In above code the data member named a which we have accessed inside class A using self keyword is instance data member of class/non static data member of class. Instance data member belongs to object of class. 
We have created 3 objects of class A. So there will be 3 copies created of data member a in RAM memory where each copy belongs to 1 object. 

Every object will have its own unique copy of the data members. 

The data member n used in class A is static data member of class A. The static data member of class is assigned initial value outside the body of all member functions of class. When we access static data member inside member functions of class we dont use self keyword, but we use class name. So we have accessed n by writing A.n not self.n.

The static member function of class is defined using syntax @staticmethod. 
In title of static member function of class we dont use self keyword. 
Here showcnt() is static member function of class A.
The main use of static data members is to count no. of objects created of class. 
There is only 1 copy created in RAM memory of static data member which is shared between all objects of class. 



write python pgm for destructor and static members
'''
class A:
   n=0
   def __init__(self):
      (A.n)=(A.n)+1
      print("Object no.",A.n,"has got created")
      self.__a=eval(input("enter value of a:"))
      

   def display(self):
       print("the value of a is",self.__a)

   def __del__(self):
      (A.n)=(A.n)-1
      print("the object whose value is",self.__a,"has got destroyed")
      print("the current no. of objects is",A.n)

   @staticmethod
   def showcnt():
      print("the no. of objects created is",A.n)

a1=A()
a2=A()
a3=A()

a1.display()
a2.display()
a3.display()

A.showcnt()
#to call static member function of class we can directly use dot operator on class #name
