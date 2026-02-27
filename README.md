Matthew Maxwell 2/23/26
Banking applications in Python
Goal --> To brush up on object oriented programming in python
Run --> python3 bank_app.py 

Developer Notes:
Setup Environment:
1. Make folder for project (use lowercase and underscores)
2. Initialized Git using git init (ls -a to see this folder)
3. Create a git ignore (echo "/venv" > .gitignore)
4. Create Environment and Enter (python3 -m venv venv) && (source venv\bin\active)
5. Main reason for creating env was to install pylint (Keeping code up to standard)
6. I should install pytest as well in the setup. 

Development Phase:
1. Create Type and Account Class
2. Create Getters and Setter so we can access and test these classes --> This ended up not being that important python != java
3. Do we need setters for the transaction class? Probably not but we will see
4. One issue: Sending Transaction objects into a list. (This will prob be a problem later) ... moving on
5. Bank Class as a central manager of all accounts. 
6. Maximum 1,000,000 accounts on this system
7. Added Create Account and Get Account methods in the bank class
8. Looking to redoing some things because things are a little shady: def __str__  or def__repr__
9. Issues with updating the objects. 
10. Made the descision since a transfer is just a deposit and a withdrawl and i'm resuing those functions we are not going to a have a specific transfer transaction
11. Transactions: Transfer could be a good implementation but for now we are chillin. 
12. Ended up creating the interface. Had some issues. Program was trying to access
13. Need to focus on creating a method of saving all information to the CSV file. 
14. We need to recover all transactions and account objects. 
15. Solution. We save everything in the program at one time to the csv file | Exit | at load we rebuild all objects and add them to the Bank.
16. When we are about to write all of the data to the csv again we delete all the previous data. 
17. If you make an account but don't perform a transaction then your account will not be saved. We need an initial deposit.  
18. Breakthrough moment. Pushed through. This we have a pretty good program so far. I'm trying to get it to crash but it wont. 
19. Testing this with bigger CSV files. Added a bunch of try except blocks to prevent crash. 
20. Added in some more features: My account details, whats my ID, Print statemnet to text file. 
21. I think this is where we end this project. 
22. This was a good step into python. 