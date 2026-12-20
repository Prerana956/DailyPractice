
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited successfully")

    def withdraw(self, amount):
        try:
            if amount > self.balance:
                raise ValueError("Insufficient balance")

            self.balance -= amount
            print("Withdrawal successful")

        except ValueError as e:
            print("Error:", e)

    def display_balance(self):
        print("Available Balance:", self.balance)


account = BankAccount(5000)

account.deposit(2000)
account.withdraw(3000)
account.withdraw(6000)
account.display_balance()
