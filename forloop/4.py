#write python program to display pattern
'''
* * * *
* * *
* *
*

'''

for i in range(1,5):
  print()
  for j in range(5,i,-1):
      print("*",end=" ")

'''
explanation of program:
when outer for loop runs 1st time,i=1
inner loop begins from j=5 to j=2, means 4 times and 4 stars are displayed in 1st row, then inner loop ends

when outer for loop runs 2nd time,i=2
inner loop begins from j=5 to j=3, means 3 times and 3 stars are displayed in 2nd row, then inner loop ends


similarly for 3rd and 4th row

'''

