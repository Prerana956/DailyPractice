'''
write python program to define function with variable length parameter of type tuple/arbitrary positional argument, the function is named product(), it will find product of inputs passed to it. Make it menu driven and alow user to pass 2 or 3 or 4 inputs
'''
def product(*m):
   p=1
   for i in m:
     p=p*i

   return p

option=int(input("enter how many nos....1. 2 nos     2. 3 nos    3. 4 nos:"))

if(option==1):
   x=eval(input("enter 1st number:"))
   y=eval(input("enter 2nd number:"))
   prod=product(x,y)
   print("the result is",prod)

elif(option==2):
   x=eval(input("enter 1st number:"))
   y=eval(input("enter 2nd number:"))
   z=eval(input("enter 3rd number:"))
   prod=product(x,y,z)
   print("the result is",prod)

elif(option==3):
   x=eval(input("enter 1st number:"))
   y=eval(input("enter 2nd number:"))
   z=eval(input("enter 3rd number:"))
   w=eval(input("enter 4th number:"))
   prod=product(x,y,z,w)
   print("the result is",prod)

else:
  print("invalid choice")