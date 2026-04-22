# BankClient.py
from BankAccMain import BankAccMain

class BankCliMain:
    def __init__(self, id_number, full_name, account=None):
        self.id_number = id_number
        self.full_name = full_name
        self.account = account

    def get_name(self):
        return self.full_name

    def get_id_number(self):
        return self.id_number

    def get_account(self):
        return self.account

    def print_details(self):
        print("===========================         ===========================")
        print(f"Client ID: {self.id_number}, Full Name: {self.full_name}")
        self.account.print_details()
        print("===========================         ===========================")