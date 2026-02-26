"""Program that simulates a banking application."""
from datetime import date
from random import randint
import csv
import sys

FILENAME = "transactions.csv"

class Transaction:
    """Creating our a single instance of a Transaction"""
    def __init__(self, type: str, amount: float, date: date):
        #Check for specific types
        accepted_types = ["deposit", "withdrawl", "transfer"]
        if type in accepted_types:
            self.type = type
        else:
            raise(ValueError)
        self.amount = amount
        self.date = date

    def get_type(self):
        """Returning the type: (deposit, withdrawl, transfer)"""
        return self.type

    def get_amount(self):
        """Returning the amount: float"""
        return self.amount

    def get_date(self):
        """Returning the date: date"""
        return self.date

    def get_info(self):
        return [self.type, self.amount, self.date]


class Account:
    """Creating a single instance of an Account"""
    def __init__(self, account_id: int, owner_name: str):
        self.account_id = account_id
        self.owner_name = owner_name
        self.balance = 0.0
        self.transactions = []

    def get_account_id(self):
        return self.account_id
    
    def get_owner_name(self):
        return self.owner_name
    
    def get_balance(self):
        return self.balance
    
    def get_transactions(self):
        return self.transactions
    
    def set_account_id(self, num):
        self.account_id = num
        print(f"{self.owner_name}'s Account ID set to {num}")
    
    def set_balance(self, balance: float):
        self.balance = balance
        
    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)

    def get_info(self):
        return self.account_id, self.owner_name, self.balance, self.transactions
    
    
    def deposit(self, amount):
        if amount > 0:
            float_amount = float(amount)
            self.balance += float_amount
            NewTransaction = Transaction("deposit", float_amount, str(date.today()))
            self.transactions.append(NewTransaction.get_info())
            print(f"Successful Deposit:",float_amount, " into ", self.account_id)
        else:
            print("Error: Negative Value")
    
    def withdrawl(self, amount):
        if amount > 0: 
            if self.balance >= amount:
                float_amount = float(amount)
                self.balance -= float_amount
                NewTransaction = Transaction("withdrawl" , float_amount, str(date.today()))
                self.transactions.append(NewTransaction.get_info())
                print(f"Successful Withdrawl:",float_amount, " from ", self.account_id)
            else:
                print("Error: Insufficient Funds")
        else:
            print("Error: Negative Value")

    def transfer(self, amount, target_account):
        if amount > 0:
            if self.balance >= amount:   
                self.withdrawl(amount)
                target_account.deposit(amount)
                float_amount = float(amount)
                print("Transfer Complete")
            else:
                print("Error: Insufficient Funds")
        else:
            print("Error: Negative Value")
        

class Bank:
    """Central Manager for our other two classes"""
    def __init__(self):
        self.accounts = {}

    def create_account(self, owner_name: str):
        """Very hard to debug when its random every time and we don't have memory
            Remeber to change this back to randint
        """
        random_account_id = randint(0,1_000_000) 
        NewAccount = Account(random_account_id, owner_name)
        self.accounts[random_account_id] = NewAccount
        print(f"New Account Created!\nName: {owner_name}\nID: {random_account_id}")
        return NewAccount 
    
    def get_account(self, account_id):
        try:
            return self.accounts[account_id].get_info()
        except (KeyError, AttributeError):
            return None
        
    def get_account_obj(self, account_id):
        try:
            return self.accounts[account_id]
        except (KeyError, AttributeError):
            return None
            
    def list_accounts(self):
        accounts_list = []
        for account_id, account in self.accounts.items():
            accounts_list.append(account.get_info())
        for account in accounts_list:
            print(account)
        return accounts_list
    
    def list_transactions(self):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                transactions.append([account.account_id, account.owner_name, account.balance] + transaction) 
        for transaction in transactions:
            print(transaction)
            
    def save_to_csv(self, filename):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                transactions.append([account.account_id, account.owner_name, account.balance] + transaction)        
        
        with open(filename, mode = 'a', newline="") as csvfile:
            writer = csv.writer(csvfile)
            for transaction in transactions:
                writer.writerow(transaction) 
               
def main():
    DATA_FILE = "transactions.csv"
    bank = Bank()
    
    print("----Bank of Maxwell----")
    
    while True:
        print("-----------------------")
        print("1.Create Account\n"
              "2.Deposit\n"
              "3.Withdrawl\n"
              "4.Transfer\n"
              "5.View Transaction History\n"
              "6.List all Accounts\n"
              "7.Exit System")
        try:
            user_input = int(input())
        except ValueError:
            print("Invalid Keystroke")
       
        if user_input == 1:
            print("What is the Name for the account?")
            name = input()
            print("-----------------------")
            bank.create_account(name)
        
        elif user_input == 2:
            print("What is your account ID?")
            account_id = int(input())
            print("What is the amount you want to deposit?")
            amount =  float(input())
            account = bank.get_account_obj(account_id)
            if account == None:
                print("Account does not exist.")
            else:
                account.deposit(amount)

        elif user_input == 3:
            print("What is your account ID?")
            account_id = int(input())
            print("What is the amount you want to withdrawl?")
            amount =  float(input())
            account = bank.get_account_obj(account_id)
            if account == None:
                print("Account does not exist.")
            else:
                account.withdrawl(amount)

        elif user_input == 4:
            print("What is your account ID?")
            account_id = int(input())
            print("What is the ID of the account you want to transfer to?")
            other_id = int(input())
            print("What is the amount you want to transfer?")
            amount = float(input())
            
            account = bank.get_account_obj(account_id)
            other_account = bank.get_account_obj(other_id)
            
            if account == None or other_account == None:
                print("Account does not exist.")
            else:
                account.transfer(amount, other_account)

        elif user_input == 5:
            bank.list_transactions()
        
        elif user_input == 6:
            bank.list_accounts()
        
        elif user_input ==7:
            sys.exit()
        
        else:
            print("Invalid Keystroke")

def debug():
    pass
        
if __name__ == "__main__":
    main()
