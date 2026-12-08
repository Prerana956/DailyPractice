'''
python pgm1 of single inheritance
A

B

B is direct subclass of A

University
data members:uname,uwebsite
member functions:accept_university()

College is subclass of University
data members:cname,cwebsite
member functions:accept_colege(),display_college()
'''

class University:
  def accept_university(self):
       self._uname=input("enter university name:")
       self._uaddress=input("enter university address:")

class College(University):
  def accept_college(self):
       self.__cname=input("enter college name:")
       self.__caddress=input("enter college address:")

  def display_college(self):
      print("the university name is",self._uname)
      print("the university address is",self._uaddress)
      print("the college name is",self.__cname)
      print("the college address is",self.__caddress)

c1=College()
c1.accept_university()
c1.accept_college()
c1.display_college()




