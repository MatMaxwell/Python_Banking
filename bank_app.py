"""Program that simulates a banking application."""
from datetime import date
from random import randint
import csv
import sys
import os

FILENAME = "transactions.csv"

class Transaction:
    """Creating our a single instance of a Transaction"""
    def __init__(self,account_id: int ,type: str, amount: float, date: date):
        #Added an id for the transaction
        self.account_id = account_id
        #Check for specific types
        accepted_types = ["deposit","withdrawl","transfer"]
        if type in accepted_types:
            self.type = type
        else:
            raise(ValueError)
        self.amount = amount
        self.date = date
    
    def __repr__(self):
        return f"{self.type}, {self.amount},{self.date} "

    def get_account_id(self):
        """Returning the account_id"""
        return self.account_id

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
            NewTransaction = Transaction(self.account_id,"deposit", float_amount, str(date.today()))
            self.transactions.append(NewTransaction)
            print(f"Successful Deposit:",float_amount, " into ", self.account_id)
        else:
            print("Error: Negative Value")
    
    def withdrawl(self, amount):
        if amount > 0: 
            if self.balance >= amount:
                float_amount = float(amount)
                self.balance -= float_amount
                NewTransaction = Transaction(self.account_id,"withdrawl" , float_amount, str(date.today()))
                self.transactions.append(NewTransaction)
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
        while True:
            random_account_id = randint(0,1_000_000)
            if random_account_id not in self.accounts.keys():
                break
        NewAccount = Account(random_account_id, owner_name)
        self.accounts[random_account_id] = NewAccount
        print(f"New Account Created!\nName: {owner_name}\nID: {random_account_id}")
        print("Make your first deposit to be saved onto the system.")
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
            print(f"{account[1]}\nID: {account[0]}\nBALANCE: {account[2]}\n-----------------------")
    
    def list_transactions(self):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                transactions.append([account.account_id, account.owner_name, account.balance] + list(transaction.get_info())) 
        for transaction in transactions:
            print(transaction)

    def history_by_id(self, num):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                if num == account_id:
                    transactions.append(transaction.get_info())
        print(f"Name: {self.accounts[num].owner_name}")
        print(f"Balance: {self.accounts[num].balance}")
        print("-----------------------")
        for transaction in transactions:
            print(transaction)
    
    def get_id_by_name(self, name: str):
        for account_id, account in self.accounts.items():
            if account.owner_name.strip().lower() == name.strip().lower():
                return account_id
        return None
    
    def print_statement(self, num):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                if num == account_id:
                    transactions.append(transaction.get_info())
        
        filename = f"statements/statement_{num}.txt"

        with open(filename, "w") as file:
            file.write(f"ID: {num}\n")
            file.write(f"Name: {self.accounts[num].owner_name}\n")
            file.write(f"Balance: {self.accounts[num].balance}\n")
            for transaction in transactions:
                file.write(f"{str(transaction)}\n")

    def save_to_csv(self, filename):
        transactions = []
        for account_id, account in self.accounts.items():
            for transaction in account.transactions:
                transactions.append([account.account_id, account.owner_name, account.balance] + transaction.get_info())       
        
        with open(filename, mode = 'a', newline="") as csvfile:
            writer = csv.writer(csvfile)
            for transaction in transactions:
                writer.writerow(transaction) 

    def clear_csv(self, filename):
        """Get first row, Delete everything, copy back first row."""
        #Get first row
        with open(filename, newline = '') as file:
            reader = csv.reader(file)
            try:
                first_row = next(reader)
            except StopIteration:
                return None
        #Delete File
        f = open(filename, "w+")
        f.close()
        #Copy back first row
        with open(filename,mode="w" ,newline='') as file:
            writer = csv.writer(file)
            writer.writerow(first_row)

    def load_from_csv(self, filename):
        csv_list = []
        account_names = []
        account_balances = []
        account_ids = []
        id_transactions = []
        obj_transactions = []
        
        #Create a reader
        with open(filename,mode="r",newline = '') as file:
            reader = csv.reader(file)
            for row in reader:
                csv_list.append(row)

        #Gather all information to recreate objects.
        for i in range(1, len(csv_list)):
            for j in range(len(csv_list[i])):
                if csv_list[i][0] not in account_ids:
                    account_ids.append(csv_list[i][0])
                if csv_list[i][1] not in account_names:
                    account_names.append(csv_list[i][1])
                if csv_list[i][2] not in account_balances:
                    account_balances.append(csv_list[i][2])
                if j % len(csv_list) == 0:
                    id_transactions.append([csv_list[i][0],csv_list[i][3],csv_list[i][4],csv_list[i][5]])

        #Create transaction objects and put them in a dictionary 
        for transaction in id_transactions:
            NewTransaction = Transaction(transaction[0],transaction[1], float(transaction[2]),transaction[3])
            obj_transactions.append(NewTransaction)

        #Create the account objects
        for i in range(0, len(account_ids)):
            NewAccount = Account(int(account_ids[i]),account_names[i])
            NewAccount.set_balance(float(account_balances[i]))
            self.accounts[int(account_ids[i])] = NewAccount
            for j in range(0, len(obj_transactions)):
                if account_ids[i] == obj_transactions[j].get_account_id():
                    NewAccount.add_transaction(obj_transactions[j])

         
def main():
    DATA_FILE = "transactions.csv"
    bank = Bank()
    bank.load_from_csv(DATA_FILE)
    print("-----------------------")
    print("----BANK OF MAXWELL----")
    print("-----------------------")
    
    while True:
        print("1.Create Account\n"
              "2.Deposit\n"
              "3.Withdrawl\n"
              "4.Transfer\n"
              "5.Transaction History\n"
              "6.List All Accounts\n"
              "7.My Account\n"
              "8.Whats my ID?\n"
              "9.Print Statement\n"
              "0.Exit\n" \
              "-----------------------")

        try:
            user_input = int(input("Input: "))
        except ValueError:
            print("Invalid Input")
       
        if user_input == 1:
            print("What is the Name for the account?")
            name = input()
            print("-----------------------")
            bank.create_account(name)
            print("-----------------------")
        
        elif user_input == 2:
            try:
                print("-----------------------")
                print("What is your account ID?")
                account_id = int(input())
                print("What is the amount you want to deposit?")
                amount =  float(input())
                account = bank.get_account_obj(account_id)
                if account == None:
                    print("Account does not exist.")
                else:
                    account.deposit(amount)
                    bank.clear_csv(DATA_FILE)
                    bank.save_to_csv(DATA_FILE)
                print("-----------------------")
            except ValueError:
                print("-----------------------")
                print("Invalid Input")
                print("-----------------------")

        elif user_input == 3:
            try:
                print("-----------------------")
                print("What is your account ID?")
                account_id = int(input())
                print("What is the amount you want to withdrawl?")
                amount =  float(input())
                account = bank.get_account_obj(account_id)
                if account == None:
                    print("Account does not exist.")
                else:
                    account.withdrawl(amount)
                    bank.clear_csv(DATA_FILE)
                    bank.save_to_csv(DATA_FILE)
                print("-----------------------")
            except ValueError:
                print("-----------------------")
                print("Invalid Input")
                print("-----------------------")

        elif user_input == 4:
            try:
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
            except ValueError:
                print("-----------------------")
                print("Invalid Input")
                print("-----------------------")

        elif user_input == 5:
            print("-----------------------")
            print("-----TRANSACTIONS------")
            print("-----------------------")
            bank.list_transactions()
            print("-----------------------")

        elif user_input == 6:
            print("-----------------------")
            print("-------ACCOUNTS--------")
            print("-----------------------")
            bank.list_accounts()
            print("-----------------------")

        elif user_input == 7:
            print("-----------------------")
            print("-------HISTORY---------")
            print("-----------------------")
            try:
                bank.history_by_id(int(input("ID: ")))
                print("-----------------------")
            except ValueError:
                print("Invalid Input")
                print("-----------------------")

        elif user_input == 8:
            print("-----------------------")
            print("What is your name?")
            try:
                account_id = bank.get_id_by_name(input("Name: "))
                if account_id == None:
                    print("No account found under that name.")
                    print("-----------------------")
                else:
                    print(f"Your ID is {account_id}")
                    print("-----------------------")
            except ValueError:
                print("Invalid Input")
                print("-----------------------")
    
        elif user_input == 9:
            print("-----------------------")
            try:
                bank.print_statement(int(input("ID: ")))
                print("Printed to statements folder.")
                print("-----------------------")
            except ValueError:
                print("Invalid Input")
                print("-----------------------")

        elif user_input == 0:
            bank.clear_csv(DATA_FILE)
            bank.save_to_csv(DATA_FILE)
            print("-----------------------")
            print("------THANK YOU!-------")
            print("-----------------------")
            sys.exit()
        
        else:
            print("Invalid Input")

def debug():
    DATA_FILE = "transactions.csv"
    bank = Bank()
    bank.load_from_csv(DATA_FILE)
    bank.list_accounts()
    bank.list_transactions()
    print(bank.accounts)
        
if __name__ == "__main__":
    main()
