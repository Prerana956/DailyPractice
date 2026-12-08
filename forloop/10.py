'''
write python program to display n terms in fibonaci series
hint: every fibonaci series begins with 0 and 1. From 3rd term onwards each new term is addition of previous 2 terms
e.g.
0 1 1 2 3 5 8 13....
'''
n=int(input("enter no. of terms to be displayed:"))

if(n<2):
  print("invalid no. of terms")

elif(n==2):
   print("0 1")

else:
  first=0
  second=1
  print(first,second)
  for i in range(1,n-1):
      third=first+second
      print(third,end=" ")
      first=second
      second=third
      #the above statements move first and second 1 position to the right in #series

           
