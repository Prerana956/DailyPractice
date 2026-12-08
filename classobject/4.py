#write python program to accept details of multiple employees and display details of #those employees whose salary > 50000

class Employee:
   def __init__(self):
      self.__ename=input("enter the employee name:")
      self.__eid=int(input("enter the employee id:"))
      self.__esalary=eval(input("enter employee salary:"))

   def display(self):
      print("The employee name is",self.__ename)
      print("The employee id is",self.__eid)
      print("The employee salary is",self.__esalary)

   def get_esalary(self):
       return self.__esalary


n=int(input("enter how many employees:"))
list1=[]

for i in range(1,n+1):
   e1=Employee()
   list1.append(e1)

#after loop ends n objects of class employee are in list1 as elements

print("the details of employee with salary greater than 50000 are:")
for e1 in list1:
   if(e1.get_esalary()>50000):
         e1.display()

'''
explanation:
each time loop runs a new element or object of class Employeeis automatically accessed and stored in e1 in above for each loop. The e1.get_esalary() is returning value of salary data member of current Employee object of list1 assigned to e1. We are comparing the value of salary of current e1 object with 50000. 

We have defined member function named get_esalary() in class Employee because salary is private data member of class Employee, so it cannot be accessed outside class Employee. 
'''

