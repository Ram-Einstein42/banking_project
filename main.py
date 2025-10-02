class Banking:
    def __init__(self, balance):
        self.balance = balance
    
    def check_balance(self):
        print(f"Your current balance is: {self.balance}")
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return False
        self.balance += amount
        print(f"Successfully deposited {amount}. New balance: {self.balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
            return False
        if amount > self.balance:
            print(f"Insufficient balance, you're trying to withdraw {amount} but only have {self.balance}")
            return False
        self.balance -= amount
        print(f"Successfully withdrew {amount}. New balance: {self.balance}")
        return True

    def transfer(self, amount, other_account):
        if amount <= 0:
            print("Transfer amount must be positive")
            return False
        if amount > self.balance:
            print("Insufficient funds for transfer")
            return False
        if self.withdraw(amount):
            other_account.deposit(amount)
            print(f"Transferred {amount} successfully!")
            return True
        return False
    

account1 = Banking(500)
account2 = Banking(2000)

account1.transfer(300, account2)

print(f"Your account 1 balance is: {account1.balance}")
print(f"Your account 2 balance is: {account2.balance}")