class BankAccount:
    def __init__(self):
        self.balance = 1000

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Not enough money!")

    def show_balance(self):
        print("Balance:", self.balance)


account = BankAccount()

account.deposit(500)
account.withdraw(200)
account.show_balance()
