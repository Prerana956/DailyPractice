#write python program to accept and display details of 2 employees, using #parameterised constructor and private data members
class Employee:
  def __init__(self,name2,id2,salary2):
     self.__name=name2
     self.__id=id2
     self.__salary=salary2

  def display(self):
      print("the employee name is",self.__name)
      print("the employee id is",self.__id)
      print("the employee salary is",self.__salary)

  
name1=input("enter employee name:")
id1=int(input("enter employee id:"))
salary1=eval(input("enter employee salary:"))

e1=Employee(name1,id1,salary1)
e1.display()

name2=input("enter employee name:")
id2=int(input("enter employee id:"))
salary2=eval(input("enter employee salary:"))

e2=Employee(name2,id2,salary2)
e2.display()
'''
explanation:
here we have defined parameterised constructor of class Employee. Inside body of parameterised constructor we have assigned values of parameters to data members of class Employee. The values of global variables of main pgm name1,id1,salary1 are passed as inputs into parameterised constructor in statement e1=Employee(name1,id1,salary1). 

'''
