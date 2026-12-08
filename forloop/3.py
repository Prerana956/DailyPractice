#write python program to display pattern
'''
*
* *
* * *
* * * *

explanation:
this pattern has 4 rows. In each row the number of stars which are getting displayed is row number. The no. of stars for each new row is increasing by 1. 
'''

for i in range(1,5):
  print()
  for j in range(1,i+1):
      print("*",end=" ")

'''
explanation of program:
when outer for loop runs 1st time,i=1
inner loop begins from j=1 to j=1, means 1 time and 1 star is displayed in 1st row, then inner loop ends

when outer for loop runs 2nd time,i=2
inner loop begins from j=1 to j=2, means 2 times and 2 star are displayed in 2nd row, then inner loop ends


when outer for loop runs 3rd time,i=3
inner loop begins from j=1 to j=3, means 3 times and 3 stars are displayed in 3rd row, then inner loop ends

similarly for 4th row

So each time outer for loop runs, inner for loop begins execution from the start means from j=1 and runs i no. of times
'''

