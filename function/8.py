#write python pgm to define function to display details of employee using #arbitrary keyword arguments
def display_employee(**d):
   print("the employee details are")
   for (k,v) in d.items():
       print(k,v)


eid=int(input("enter employee id:"))
ename=input("enter employee name:")
esalary=eval(input("enter employee salary:"))

display_employee(eid1=eid,ename1=ename,esalary1=esalary)

