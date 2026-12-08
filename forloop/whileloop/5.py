#write python pgm to accept number and find if prime or composite
#e.g. prime number means number which has 2 factors 1 and itself

a=int(input("enter number:"))

if(a==1):
  print("1 is neither prime nor composite")

else:
  cnt=0
  i=1
  while(i<=a):
    if(a%i==0): #means a is divisible by i
       cnt=cnt+1
    i=i+1
  
  if(cnt==2): #means number has only 2 factors
     print("number is prime")

  else:
     print("number is composite")




