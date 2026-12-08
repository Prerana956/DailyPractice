'''
write python program to display pattern
       *
      ***
     *****
    *******
'''
for i in range(1,5):
   print()
   for j in range(1,50-i):
       print(end=" ")

   for j in range(1,2*i):
       print("*",end="")



