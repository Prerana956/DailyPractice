'''
write python pgm for hierarchial inheritance

		A

B				C

Here B and C are direct subclasses of A. There is no inheritance relation between B and C

		Player

CricketPlayer		HockeyPlayer

'''
class Player:
   def __init__(self):
      self._pname=input("enter player name:")
      self._page=eval(input("enter player age:"))
      self._nmatches=int(input("enter how many matches:"))


class CricketPlayer(Player):
     def __init__(self):
        super().__init__()
        self.__nruns=int(input("enter how many runs:"))
        self.__nwickets=int(input("enter how many wickets:"))
  
     def display_cricket(self):
           print("the cricket player name is",self._pname)
           print("the cricket player age is",self._page)
           print("the cricket player no. of matches is",self._nmatches)
           print("the cricket player runs are",self.__nruns)
           print("the cricket player wickets are",self.__nwickets)


class HockeyPlayer(Player):
     def __init__(self):
        super().__init__()
        self.__ngoals=int(input("enter how many goals:"))
     
     def display_hockey(self):
           print("the hockey player name is",self._pname)
           print("the hockey player age is",self._page)
           print("the hockey player no. of matches is",self._nmatches)
           print("the hockey player goals are",self.__ngoals)
   

option=eval(input("enter choice...1. cricket player     2. hockey player:"))

if(option==1):
   c1=CricketPlayer()
   c1.display_cricket()

elif(option==2):
   h1=HockeyPlayer()
   h1.display_hockey()

else:
   print("invalid choice")

