#write python program to define factorial() function using #recursion

def factorial(n):
   if(n==0):
      return 1

   else:
     return n*factorial(n-1)

f=factorial(3)
print("the factorial is",f)
