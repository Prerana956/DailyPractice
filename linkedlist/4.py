
# Python Pgm to validate email. If email begins with digit generate exception of type P,
# if email doesnt contain @ then generate exception of type Q. If email doesnt
# contain dot symbol then generate exception of R type.

# Make user keep reentering email until valid email is not entered

class P(Exception):
    def __init__(self,str):
        super().__init__(str)


class Q(Exception):
    def __init__(self, str):
        super().__init__(str)

class R(Exception):
    def __init__(self, str):
        super().__init__(str)



def validate_email(email):
    while True:
        flag=0
        try:
            if(email[0].isdigit()==True):
                p1=P("Email beginning with digit")
                raise p1

            elif('@' not in email):
                q1=Q("@ not present in email")
                raise q1

            elif ('.' not in email):
                r1 = R("Dot not present in email")
                raise r1

        except P as p1:
            print(p1)
            flag=1
        except Q as q1:
            print(q1)
            flag = 1
        except R as r1:
            print(r1)
            flag = 1

        finally:
            if(flag==1):
                email=input("\n Please reenter email:")
            else:
                print("Email is valid")
                break



email=input("\n Enter email:")
validate_email(email)