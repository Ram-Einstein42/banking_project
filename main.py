class Banking:
    def __init__(self, balance):
        self.balance = balance
    

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawl amount must be positive")
        if amount > self.balance:
            print(f"Insuffieicient balance, you're trying to withdraw {amount} but only have {self.balance}")
        self.balance -= amount
        return amount


account1 = Banking(500)
account2 = Banking(2000)

account1.deposit(account2.withdraw(500))
print(account1.balance)
print(account2.balance)