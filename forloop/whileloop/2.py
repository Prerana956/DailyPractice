#Write python pgm to find sum of odd numbers from 1 to 100 using while
i=1
sum=0
while(i<=100):
   if(i%2!=0):
      sum=sum+i
   i=i+1

print("the sum of odd nos from 1 to 100 is",sum)

'''
explanation of program:
when we find addition of multiple numbers the initial value of the variable we use for finding addition will begin from 0, so initially sum=0.
the statement sum=sum+i belongs to if block which is inside while loop. The statement i=i+1 is outside if block but inside while loop. So indentation of the statements i=i+1 and title of if block is same/

The statement sum=sum+i is inside if block because sum value must be updated only when condition of if block is true. 
'''
