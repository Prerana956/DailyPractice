#write python pgm to accept number and find factors
#e.g. factors of 48=1,2,3,4,6,8,12,24,48

a=int(input("enter number:"))
i=1
while(i<=a):
  if(a%i==0):
     print(i,end=" ")
  i=i+1




