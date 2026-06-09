
"""
20. The Banking System: Managing Accounts with OOP
Scenario:
Simulate a simple bank system: create accounts, deposit, withdraw, and check balances.

What you’ll learn:
Using classes for real-life simulations
Method design and data encapsulation

Task:
Log Session a BankAccount class with methods for deposit, withdraw, and balance check.

Example:
Start with balance 1000, deposit 500, withdraw 300, show balance.

Expected Output:
1200
"""

#BankAccount class
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def check_balance(self):
        return self.balance

#Create account with initial balance
account = BankAccount(1000)

#Perform transactions
account.deposit(500)
account.withdraw(300)

#Show balance
print(account.check_balance())
