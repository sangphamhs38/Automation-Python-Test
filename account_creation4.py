'''
Account creation using a dictionary
it's a better solution in case you want delete a bank account
'''

from Main_Bank_VersionX import *

accountsDict = {}
counter = 0

# creating first account
oAccount = Account('Joe', "123", 500)
print("ACCOUNTS IN LIST:")
print("Name: ", oAccount.name)
print("Password: ", oAccount.password)
accountsDict[counter] = oAccount
print("Balance: ", accountsDict[0].show())
print("-----------------------------------")
counter += 1

# creating second account
oAccount = Account("Mary", "456", 800)
print("Name: ", oAccount.name)
print("Password: ", oAccount.password)
accountsDict[counter] = oAccount
print("Balance: ", accountsDict[1].show())
print()
print("===================================")
print()
counter += 1

print("Balance: ", accountsDict[1].show())
print()
print("===================================")
print()
# using the 2 objects in the dictionary
accountsDict[0].show()
accountsDict[1].show()
accountsDict[1].deposit(300)
accountsDict[1].show()
print("SECOND ACCOUNT AFTER DEPOSIT 300:")
print("Name: Mary")
print("Password: 456")
print("Balance: ", accountsDict[1].show())
print()
print("===================================")
print()

# creating account from user inputs
userName = input("Creating bank account, insert name: ")
userPassword = input("Insert password: ")
userBalance = int(input("Starting balance: "))
oAccount = Account(userName, userPassword, userBalance)

# insert the new user in the dictionary
accountsDict[counter] = oAccount
print("NEW ACCOUNT HAVE JUST CREATED: ")
print("Name: ", userName)
print("Password: ", userPassword)
print("Balance: ", accountsDict[2].show())

# using the new object
print(accountsDict[2].show())
accountsDict[2].withdraw(700)
print(accountsDict[2].show())

print("NEW ACCOUNT AFTER WITHDRAW 700: ")
print("Name: ", userName)
print("Password: ", userPassword)
print("Balance: ", accountsDict[2].show())