'''
write python pgm to accept number from user and find sum of digits
e.g.
if number entered is 7819, then sum of digits=7+8+1+9=25
'''
a=int(input("enter number:"))
sum=0

while(a!=0):
  lastdigit=a%10
  sum=sum+lastdigit
  a=a//10

print("the sum of digits is",sum)


'''
explanation of program:
let a=7819,sum=0
when loop runs 1st time loop condition is true.lastdigit=9, sum=0+9=9,a=7819//10=floor value of 781.9=781

a=781,sum=9
when loop runs 2nd time, condition is true. lastdigit=1,sum=9+1=10,a=781//10=floor value of 78.1=78

a=78,sum=10
....
'''

