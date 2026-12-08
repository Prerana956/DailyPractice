'''
write python program for multi level inheritance
A

B

C

B is direct subclass of A, C is direct subclass of B and C is indirect subclass of A

University

College

Professor
'''
class University:
  def accept_university(self):
       self._uname=input("enter university name:")
       self._uaddress=input("enter university address:")

class College(University):
  def accept_college(self):
       self._cname=input("enter college name:")
       self._caddress=input("enter college address:")

class Professor(College):
  def accept_professor(self):
      self.__pname=input("enter professor name:")
      self.__pmobno=input("enter professor mobile:")

  def display_professor(self):
      print("the university name is",self._uname)
      print("the university address is",self._uaddress)
      print("the college name is",self._cname)
      print("the college address is",self._caddress)
      print("the professor name is",self.__pname)
      print("the professor mobile number is",self.__pmobno)



p1=Professor()
p1.accept_university()
p1.accept_college()
p1.accept_professor()
p1.display_professor()





