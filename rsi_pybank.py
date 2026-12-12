# Ema Kaludjerovic, November 19, 2022

# global variable and empty dictionary
accounts = {}

# read the file with account info -> accounts
# along the way split, cast, etc., i.e., all the things
def read():
    # open
    f = open('pybank.txt')
    # read from or write to; split on ","; get rid of \n
    lines = f.readlines()
    # for each line
    for line in lines:
        values = line.strip().split(",")
        accounts[values[0]] = float(values[1])
    # there should be 2 values, name and balance
    # close
    f.close()

# accounts -> file
# along the way joining the key and value, separated by "," and terminated by a \n 
def write():
    # open w/ 'w' mode
    f = open('pybank.txt', 'w')
    # loop through accounts; join key and value, separate by "," and add the \n in again
    for name, balance in accounts.items():
        f.write(name + ',' + str(balance) + '\n')
    # close
    f.close()

# defining the deposit function
def calcdeposit(name, deposit):
    accounts[name] = accounts[name] + deposit
    write()
    return accounts[name]

# defining the withdrawal function
def calcwithdrawal(name, withdrawal):
    if withdrawal <= accounts[name]:
        accounts[name] = accounts[name] - withdrawal
        write()
        return accounts[name]
    else:
        print("Sorry, you do not have enough in your balance for that.")

# defining the customer information function
def displayinfo(name):
    if accounts[name] != 0:
        print('{}\'s current balance is ${}.'.format(name, accounts[name]))
    else:
        print('{}\'s balance is empty.'.format(name))

# defining the menu function
def menu():
    return int(input("Enter 1 to make a deposit, 2 to make a withdrawal, or 9 to quit."))

# entry screen - welcomes the user to PyBank
def entryscreen():
    print("Welcome to PyBank!")
    print("-----------------")
    print("-----------------")

# check if the user exists already
def userexists(name):
    if name in accounts:
        return True
    return False

# create account!
def createaccount(name):
    balance = float(0)
    while userexists(name):
        print("That name has already been taken. Please choose a different username.")
        name = input("Please enter your first name (it will be your user ID): ")
    print("Because you are a new user, your balance will start at 0 until you deposit something in there or transfer from a previous account.")
    accounts[name] = balance
    write()
    print("Congratulations, you've successfully created an account with PyBank.")
# asking the user to either login with an existing account or create a new one

# call the entryscreen()
loggedin = False
read()

entryscreen()
accountchoice = input("Press 1 to log in or 2 to create an account: ")

while not loggedin:
    if accountchoice == "1":
        name = input("Please enter your first name: ")
        if userexists(name):
            loggedin = True
            print("Hi there, {}!".format(name))
            continue
        else:
            print("Sorry! We couldn't find an account with that name. Please try again.")
            accountchoice = input("Press 1 to log in or 2 to create an account: ")
            continue
    else:
        name = input("Please enter your first name (it will be your user ID): ")
        createaccount(name)
        loggedin = True




# main program loop
while True:
    number = menu()
    if number == 1:
        deposit = int(input('What would you like to deposit? $ '))
        balance = calcdeposit(name, deposit)
        displayinfo(name)
    elif number == 2:
        withdrawal = int(input('Enter your withdrawal amount: $ '))
        balance = calcwithdrawal(name, withdrawal)
        displayinfo(name)
    elif number == 9:
        print("Thanks for choosing PyBank!")
        print("{}'s balance is ${}.".format(name, accounts[name]))
        break
    else:
        print("Please choose an option.")
