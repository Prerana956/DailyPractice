#write python program to find factorial of number
#factorial of number is product of all numbers from 1 to that number
#e.g. factorial of 5=1*2*3*4*5=120

a=int(input("enter number:"))
i=1
fact=1

while(i<=a):
  fact=fact*i
  i=i+1

print("the factorial is",fact)

'''
explanation of program:
Let a=3
fact=1
i=1

when loop runs 1st time, fact=1*1=1
i=1+1=2

when loop runs 2nd time,fact=1,i=2, fact=1*2=2
i=2+1=3


when loop runs 3rd time,fact=2,i=3, fact=2*3=6
i=3+1=4

when loop runs 4th time loop condition i<=a is false.so loop ends
fact=6 is factorial
'''



