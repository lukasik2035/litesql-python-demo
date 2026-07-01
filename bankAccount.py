class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    

    def deposite(self, amount):
        pass

    def withdraw(self, amount):
        withdraw_amount = self.balance - amount
        if withdraw_amount < 0:
            raise EOFError
        self.balance = withdraw_amount

    def show_balance():
        pass



account = BankAccount("Marcin", 200)

account.withdraw(50)
print(account.balance)
account.withdraw(50)
print(account.balance)
account.withdraw(150)
print(account.balance)
