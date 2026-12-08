#write python program to define function named display_student() which #display details name,rno and per of student accepted from user but details #are displayed using non positional arguments/keyword arguments

def display_student(sname,srno,sper):
   print("the student name is",sname)
   print("the student rollno is",srno)
   print("the student percentage is",sper)


name=input("enter student name:")
rollno=int(input("enter rollno:"))
per=eval(input("enter percentage:"))

display_student(srno=rollno,sper=per,sname=name)

