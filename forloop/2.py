#write python pgm to accept 2 numbers and find power of 1 number raised to #other using for loop
#a raised to b=a multiplied by itself b times

a=int(input("enter 1st number:"))
b=int(input("enter 2nd number:"))
p=1

for i in range(1,b+1):
   p=p*a

print("the power is",p)

'''
explanation of program:
here the loop runs b times and each time loop runs we multiply p with a and store product again into p. Initiall p=1 because we are using p to find product of many nos. 
'''