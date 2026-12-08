#write python program to pass 2 numbers as inputs and find their #subtraction using user defined function named subtract
def subtract(x,y):
   p=x-y
   return p

a=eval(input("enter 1st number:"))
b=eval(input("enter 2nd number:"))

s=subtract(a,b)
print("the subtraction is",s)


