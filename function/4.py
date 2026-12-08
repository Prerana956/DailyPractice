#write python program to define function named string_operations() which #accepts 2 inputs and which will return their #concatenation,comparisn,upper and lower case in same statement

def string_opns(s3,s4):
   res1=s3+s4
   res2=(s3==s4)
   res3=s3.upper()
   res4=s3.lower()
   return(res1,res2,res3,res4)


s1=input("enter 1st string:")
s2=input("enter 2nd string:")

res=string_opns(s1,s2)
print("the concatenation is",res[0])
print("the comparison is",res[1])
print("the upper case is",res[2])
print("the lower case is",res[3])


