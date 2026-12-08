'''
Hybrid inheritance:
A

B	    C

   D

Here B is direct subclass of A. B and C are direct superclasses of D. 
There is no inheritance between A and C, there is no inheritanve between B and C
This is combination of multi level inheritance(A-B-D) and multiple inheritance((B C)-D)

University

College		School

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

class School:
  def accept_school(self):
       self._sname=input("enter school name:")
       self._saddress=input("enter school address:")


class Professor(College,School):
  def accept_professor(self):
      self.__pname=input("enter professor name:")
      self.__pmobno=input("enter professor mobile:")

  def display_professor(self):
      print("the university name is",self._uname)
      print("the university address is",self._uaddress)
      print("the college name is",self._cname)
      print("the college address is",self._caddress)
      print("the school name is",self._sname)
      print("the school address is",self._saddress)
      print("the professor name is",self.__pname)
      print("the professor mobile number is",self.__pmobno)



p1=Professor()
p1.accept_university()
p1.accept_college()
p1.accept_school()
p1.accept_professor()
p1.display_professor()




