'''
Account creation putting all the in a list
'''

from Main_Bank_VersionX import *
accounts_list = []

# objects creation and adding in the list
oAccount = Account("Joe", "123", 1000)
accounts_list.append(oAccount)
print("ACCOUNTS IN LIST:")
print("Name: ", oAccount.name)
print("Password: ", oAccount.password)
print("Balance: ", accounts_list[0].show())
print("-----------------------------------")
oAccount = Account("Mary", "456", 800)
print("Name: ", oAccount.name)
print("Password: ", oAccount.password)
print("Balance: ", accounts_list[1].show())
print("===================================")
accounts_list.append(oAccount)

# using the objects
# the indexes are the bank account number
accounts_list[1].show()
accounts_list[0].show()
accounts_list[0].deposit(50)
accounts_list[0].show()
print("FIRST ACCOUNT AFTER DEPOSIT 50:")
print("Name: Joe")
print("Password: 123")
print("Balance: ", accounts_list[0].show())

# creating the object with user input and then putting in the list
userName = input("Creating another account,  Name: ")
userPassword = input("Insert password: ")
userBalace = int(input("Start balance: "))

oAccount = Account(userName, userPassword, userBalace)
accounts_list.append(oAccount)
print("NEW ACCOUNT HAVE JUST CREATED: ")
print("Name: ", userName)
print("Password: ", userPassword)
print("Balance: ", accounts_list[2].show())

# using the last object
accounts_list[2].show()
accounts_list[2].deposit(150)
accounts_list[2].show()
print("NEW ACCOUNT AFTER DEPOSIT 150: ")
print("Name: ", userName)
print("Password: ", userPassword)
print("Balance: ", accounts_list[2].show())