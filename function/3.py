#write python program to define multiple functions for finding #factorial,sum of digits and number of digits
def factorial(x):
  fact=1
  i=1
  while(i<=x):
    fact=fact*x
    i=i+1
  return fact


def sum_digits(x):
  sum=0
  while(x!=0):
    lastdigit=x%10
    sum=sum+lastdigit
    x=x//10
  return sum


def no_digits(x):
  cnt=0
  while(x!=0):
    cnt=cnt+1
    x=x//10
  return cnt


a=eval(input("enter number:"))
option=int(input("enter choice....1. factorial     2. sum of digits    3. no. of digits:"))

if(option==1):
   f=factorial(a)
   print("the factorial is",f)


elif(option==2):
   s=sum_digits(a)
   print("the sum of digits is",s)

elif(option==3):
   c=no_digits(a)
   print("the no. of digits is",c)

else:
  print("invalid choice")



