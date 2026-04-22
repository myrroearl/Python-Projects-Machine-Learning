#MyBankSystem

from decimal import Decimal
import os
import mysql.connector
from BankAccMain import BankAccMain
from BankCliMain import BankCliMain

class BanksystemSimon:
    def __init__(self):
        self.connection = self.connect_to_database()
        self.cursor = self.connection.cursor()
        self.accounts_list = [] 

    def connect_to_database(self):
        try:
           return mysql.connector.connect(
            user="root",
            password="",
            host="localhost",
            database="banksystem_simon",
            autocommit=True  
           )
        except mysql.connector.Error as e:
          print(f"Error connecting to MariaDB: {e}")
          exit()


    def createAcc(self, account_id, client_id, initial_balance=0.0):
        try:
            self.cursor.execute('INSERT INTO accounts (account_id, client_id, balance) VALUES (%s, %s, %s)',
                                (account_id, client_id, initial_balance))
            self.connection.commit()
            return self.cursor.lastrowid
        except mysql.connector.Error as e:
            print(f"Failed to create client: {e}")
            return None

    def createClnt(self, client_id, client_name):
        try:
            self.cursor.execute('INSERT INTO clients (client_id, client_name) VALUES (%s, %s)',
                                (client_id, client_name))
            self.connection.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Failed to create client: {e}")
            return False
    

    def findClnt(self, client_id):
        try:
            self.cursor.execute('SELECT * FROM clients WHERE client_id = %s', (client_id,))
            client_data = self.cursor.fetchone()

            if client_data:
                
                self.cursor.execute('SELECT account_id FROM accounts WHERE client_id = %s', (client_id,))
                account_ids = [row[0] for row in self.cursor.fetchall()]

                if account_ids:
                   
                    accounts = [self.findAcc(account_id) for account_id in account_ids]

                    print("===========================         ===========================")
                    print(f"CLIENT ID: {client_data[0]}, Name: {client_data[1]}")
                    print("Interlinked accounts::")
                    print("===========================         ===========================")
                    for account in accounts:
                        if account:
                            print("===========================         ===========================")
                            print(f"  ACCOUNT ID: {account.get_id_number()}, BALANCE: ${account.get_balance():.2f}")
                            print("===========================         ===========================")
                        else:
                            print("  Invalid account details.")

                    return BankCliMain(client_data[0], client_data[1], accounts)
                else:
                   
                    print(f"Client ID: {client_data[0]}, Name: {client_data[1]} (No Interlinked accounts:)")
                    return BankCliMain(client_data[0], client_data[1], None)
            else:
                print("Client not found.")
                return None
        except mysql.connector.Error as e:
            print(f"Error finding client: {e}")
            return None
            
  
    def findAcc(self, account_id):
     try:
        self.cursor.execute('SELECT * FROM accounts WHERE account_id = %s', (account_id,))
        account_data = self.cursor.fetchone()
        if account_data:
            account = BankAccMain(account_data[0], account_data[1])
            print("===========================         ===========================")
            print(f"Account found: Account ID: {account.get_id_number()}, Balance: ${account.get_balance():.2f}")
            print("===========================         ===========================")
            return account
        else:
            return None
     except mysql.connector.Error as e:
        print(f"Error finding account: {e}")

    def listAllAcc(self):
        try:
            self.cursor.execute('SELECT * FROM accounts')
            accounts = self.cursor.fetchall()
            print("____________________________________________________________________")
            print("=================     List of all accounts:     ===================")
           
            for account_data in accounts:
                account = BankAccMain(account_data[0], account_data[1])
                account.print_details()
        except mysql.connector.Error as e:
            print(f"Encountered an error while attempting to list accounts.: {e}")
            
    def listAllClnt(self):
        try:
            self.cursor.execute('SELECT * FROM clients')
            clients = self.cursor.fetchall()
            print("List of all clients:")
            for client_data in clients:
                print(f"Client ID: {client_data[0]}, Name: {client_data[1]}")
                print("____________________________________________________________________")
        except mysql.connector.Error as e:
            print(f"Encountered an error while attempting to display the list of clients. {e}")

          
    def depToAcc(self):
        print("____________________________________________________________________")
        account_id = int(input("Please provide the Account ID for the deposit: "))
        print("____________________________________________________________________")
        account = self.findAcc(account_id)
        if account:
           print("____________________________________________________________________")
           amount = Decimal(input("Please provide the deposit amount: "))
           print("____________________________________________________________________")
           if account.deposit(amount):
              print("===============   Deposit successful. ==============")
              print(f"New balance: {account.get_balance()}")
              self.updateAcc(account_id, account.get_balance())
              
           else:
             print("Invalid deposit amount.")
        else:
          print("Account not found.")

    def withdrawMoneyAcc(self):
        print("===========================         ===========================")
        account_id = int(input("Please enter the Account ID for withdrawal: "))
        print("===========================         ===========================")
        account = self.findAcc(account_id)
        if account:
           print("===========================         ===========================")
           amount = Decimal(input("Please provide the withdrawal amount: "))
           print("____________________________________________________________________")
           if account.withdraw(amount):
              print("===============    Withdrawal successful.   ================")
              self.updateAcc(account_id, account.get_balance())

            
           else:
            print("Invalid withdrawal amount or insufficient balance.")
        else:
          print("Account not found.")

    def updateAcc(self, account_id, new_balance):
        try:
            self.cursor.execute('UPDATE accounts SET balance = %s WHERE account_id = %s', (new_balance, account_id))
            self.connection.commit()

       
            updated_account = self.findAcc(account_id)
            if updated_account:
               print(f"Account {account_id} updated successfully. New balance: {new_balance}")
            else:
               print("Error fetching updated account details.")
        except mysql.connector.Error as e:
           print(f"Error updating account: {e}")
   
    def newAcc(self):
        while True:
            print("===========================         ===========================")
            account_id = int(input("Provide the Account ID: "))
            print("===========================         ===========================")
            client_id = int(input("Provide the associated client ID: "))
            print("===========================         ===========================")
            initial_balance = Decimal(input("Provide the initial balance: "))
            print("____________________________________________________________________")

            if self.findClnt(client_id) is None:
                print("===========================         ===========================")
                print("Unable to find associated client. Kindly create the client before proceeding.")
                print("===========================         ===========================")
                return

            if self.findAcc(account_id) is None:
                self.createAcc(account_id, client_id, initial_balance)
                print("===================   New account created successfully.  =====================")
                break
            else:
                print("The provided Account ID is already in use. Kindly select another one.")

    def accManageMenu(self):
        while True:
            print("===============     ++++++++++     ===============     ++++++++++     ================")
            print("|                            Account Management Menu:                                |")
            print("|                            1. New Account                                          |")
            print("|                            2. List All Accounts                                    |")
            print("|                            3. Find an Account                                      |")
            print("|                            4. Deposit to an Account                                |")
            print("|                            5. Withdraw from an Account                             |")
            print("|                            6. Return to Main Menu                                  |")
            print("===============     ++++++++++     ===============     ++++++++++     ================")
            choice = input("|============= |Enter your choice |=============>: ")

            if choice == "1":
                self.newAcc()
            elif choice == "2":
                self.listAllAcc()
            elif choice == "3":
                print("===========================         ===========================")
                account_id = int(input("Enter Account ID to find: "))
                self.findAcc(account_id)
                print("===========================         ===========================")
            elif choice == "4":
                self.depToAcc()
            elif choice == "5":
                self.withdrawMoneyAcc()
            elif choice == "6":
                break
            else:
                print("Invalid choice. Please try again.")

    def clntManageMenu(self):
     while True:
        print("===============     ++++++++++     ===============     ++++++++++     ================")
        print("|                             Client Management Menu:                                |")
        print("|                             1. New Client                                          |")
        print("|                             2. List All Clients                                    |")
        print("|                             3. Find a Client                                       |")
        print("|                             4. Return to Main Menu                                 |")
        print("===============     ++++++++++     ===============     ++++++++++     ================")

        choice = input("|============= |Enter your choice |=============>: ")

        if choice == "1":
            self.newClient()
        elif choice == "2":
            self.listAllClnt()
        elif choice == "3":
            client_id = int(input("Enter Client ID to find: "))
            self.findClnt(client_id)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

    def newClient(self):
        print("===========================         ===========================")
        client_id = int(input("Please input the Client ID: "))
        print("===========================         ===========================")
        client_name = input("Please input the client name: ")
        print("===========================         ===========================")
        if self.createClnt(client_id, client_name):
            print("New client created successfully.")
        else:
            print("Failed to create a new client.")
            
    def mainMenu(self):
        while True:
            print("===============     ++++++++++     ===============     ++++++++++     ================")
            print("|                               Main Menu:                                           |")
            print("|                               1. Account Management                                |")
            print("|                               2. Client Management                                 |")
            print("|                               3. Quit                                              |")
            print("===============     ++++++++++     ===============     ++++++++++     ================")

            choice = input("|=============         Enter your choice        =============|: ")

            if choice == "1":
                self.accManageMenu()
            elif choice == "2":
                self.clntManageMenu()
            elif choice == "3":
                print("Exiting the program. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

    def __del__(self):
        try:
            self.connection.close()
        except mysql.connector.Error as e:
            print(f"Error closing database connection: {e}")


if __name__ == "__main__":
    bank_system = BanksystemSimon()
    bank_system.mainMenu()