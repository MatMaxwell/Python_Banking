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
2. Create Getters and Setter so we can access and test these classes
3. Do we need setters for the transaction class? Probably not but we will see
4. One issue: Sending Transaction objects into a list. (This will prob be a problem later) ... moving on
5. Bank Class as a central manager of all accounts. 
6. Maximum 1,000,000 accounts on this system
7. Added Create Account and Get Account methods in the bank class
8. 