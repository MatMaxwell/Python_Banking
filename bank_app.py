"""Program that simulates a banking application."""
from datetime import date
from random import randint
import csv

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
            if self.accounts[account_id] != None:
                return self.accounts[account_id].get_info()
        except KeyError:
            return "Account does not exist."
        
    def get_account_obj(self, account_id):
        try:
            if self.accounts[account_id] != None:
                return self.accounts[account_id]
        except KeyError:
            return "Account does not exist."
            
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
    
    
    MaxBank = Bank()
    Account_1 = MaxBank.create_account("Matthew Maxwell")
    Account_2 = MaxBank.create_account("Jacob Jones")
    Account_1.deposit(500)
    MaxBank.list_accounts()
    Account_1.transfer(50, Account_2)
    MaxBank.list_accounts()
    MaxBank.list_transactions()
    MaxBank.save_to_csv(DATA_FILE)


if __name__ == "__main__":
    main()
