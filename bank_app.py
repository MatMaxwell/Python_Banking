"""Program that simulates a banking application."""
from datetime import date
from random import randint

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
        return self.type
    
    def get_amount(self):
        return self.amount
    
    def get_date(self):
        return self.date
    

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
    
    def set_balance(self, balance: float):
        self.balance = balance
        
    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)

    def display_info(self):
        return [self.account_id, self.owner_name, self.balance, self.transactions]

class Bank:
    """Central Manager for our other two classes"""
    def __init__(self):
        self.accounts = {}

    def create_account(self, owner_name: str):
        random_account_id = 500
        NewAccount = Account(random_account_id, owner_name)
        self.accounts[random_account_id] = NewAccount
        return NewAccount.display_info() 
    
    def get_account(self, account_id):
        try:
            if self.accounts[account_id] != None:
                return self.accounts[account_id].display_info()
        except KeyError:
            return "Account does not exist."
            
        
            
                


         


def main():
    MaxBank = Bank()
    print(MaxBank.create_account("Matthew Maxwell"))
    print(MaxBank.get_account(400))
    

if __name__ == "__main__":
    main()
