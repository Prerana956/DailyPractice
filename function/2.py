'''
write python pgm to define multiple functions for addition,subtraction,multiplication,division.... and make it menu driven
'''
import math
def add(x,y):
  s=x+y
  return s

def subtract(x,y):
  s=x-y
  return s

def multiply(x,y):
  s=x*y
  return s

def divide(x,y):
  s=x/y
  return s

def remainder(x,y):
  s=x%y
  return s


def power(x,y):
  s=x**y
  return s

def root(x):
  s=math.sqrt(x)
  return s



a=eval(input("enter 1st number:"))
b=eval(input("enter 2nd number:"))

option=int(input("enter choice....1. addition    2. subtraction    3. multiplication    4. division     5. remainder     6. power     7. square root:"))

if(option==1):
  res=add(a,b)
  print("the addition is",res)


elif(option==2):
  res=subtract(a,b)
  print("the subtraction is",res)

elif(option==3):
  res=multiply(a,b)
  print("the multiplication is",res)

elif(option==4):
  res=divide(a,b)
  print("the division is",res)


elif(option==5):
  res=remainder(a,b)
  print("the remainder is",res)


elif(option==6):
  res=power(a,b)
  print("the power is",res)


elif(option==7):
  res=root(a,b)
  print("the square root is",res)


else:
  print("invalid choice")

