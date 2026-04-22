# BankAccount.py

from decimal import Decimal

class BankAccMain:
    def __str__(self):
        print("===========================         ===========================")
        return f"ACCOUNT ID: {self.id_number}, BALANCE: ${self.balance:.2f}"
    print("===========================         ===========================")
    def __init__(self, id_number, balance=0.0, interest_rate=0.0):
        self.id_number = id_number
        self.balance = balance
        self.interest_rate = interest_rate

    def get_balance(self):
        return self.balance

    def get_interest_rate(self):
        return self.interest_rate

    def get_id_number(self):
        return self.id_number

    def print_details(self):
        print("===========================         ============================")
        print(f"ACCOUNT ID: {self.id_number}, Balance: ${self.balance:.2f}")
        print("===========================         ============================")

    def deposit(self, amount):
        if amount >= 0:
            
            amount_decimal = Decimal(str(amount))
            self.balance += amount_decimal
            return True
        else:
            return False

    def withdraw(self, amount):
        amount_decimal = Decimal(amount)  
        if amount_decimal > 0 and self.balance >= amount_decimal:
            self.balance -= amount_decimal
            return True
        else:
            return False