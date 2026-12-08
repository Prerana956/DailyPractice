'''
write python program to define function named sum() with 3 parameters and each of them have default value 0, and based on choice of user perform addition of 2 or 3 nos
'''
def sum(x=0,y=0,z=0):
   s=x+y+z
   return s

option=int(input("enter how many numbers....1. 2 numbers    2.3 number:"))

if(option==1):
   a=eval(input("enter 1st number:"))
   b=eval(input("enter 2nd number:"))
   c=sum(a,b)
   print("the sum is",c)


elif(option==2):
   a=eval(input("enter 1st number:"))
   b=eval(input("enter 2nd number:"))
   c=eval(input("enter 3rd number:"))
   d=sum(a,b,c)
   print("the addition is",d)

else:
   print("invalid choice")


   