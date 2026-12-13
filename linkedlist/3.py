#Python pgm to generate user defined exception of class type named BankException
#when bank customer is performing transactions on the bank account
#and if user tries to overdraw then exception of type BankException must be generated
#and caught and handled. Make user driven program

class BankException(Exception):
    def __init__(self,str1):
        super().__init__(str1)


class BankAccount:
    def __init__(self):
        self.balance=eval(input("\n Enter initial balance:"))

    def withdraw(self):
        amt=eval(input("\n Enter amount to be withdrawn:"))
        try:
            if(self.balance>=amt):
                self.balance=self.balance-amt
                print("Withdraw is successful")
            else:
                b1=BankException("Balance is insufficient")
                raise b1

        except BankException as b1:
            print(b1)

    def deposit(self):
        amt = eval(input("\n Enter amount to be deposited:"))
        self.balance=self.balance+amt
        print("Deposit is successful")

    def display_balance(self):
        print("The current balance is Rs.",self.balance)


b=BankAccount()
while True:
    option=eval(input("\n Enter choice...1. Withdraw    2. Deposit    3. Display balance    4. Exit:"))
    if(option==1):
        b.withdraw()

    elif (option == 2):
        b.deposit()
    elif (option == 3):
        b.display_balance()
    elif(option==4):
        break
    else:
        print("Invalid choice")