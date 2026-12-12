# Ema Kaludjerovic, Nov. 21, 2022

# global variables
contacts = {}
loop = True
# functions

# read the file
def read():
    # open
    f = open('contacts.txt')
    # read, split, remove '\n'
    lines = f.readlines()
    # for each line loop, key and value
    for line in lines:
        values = line.strip().split(":")
        contacts[values[0]] = values[1].replace(" ","")
    # close
    f.close()

# write to the file
def write():
    # open
    f = open("contacts.txt", 'w')
    # loop through the contacts dictionary and add back in everything that was removed
    for name, address in contacts.items():
        f.write(name + ":" + " " + address + "\n")
    # close
    f.close()

# OPTION 1: add, edit the dictionary
def addedit():
    # ask user the name of the contact
    name = input("Enter the name of the contact: ")
    # ask user for the new/updated address
    address = input("Enter the contact address/number: ")
    # add this to the dictionary
    contacts[name] = address
    # call the write function in order to add it
    write()
    # confirmation
    print("Contact successfully added!")

# OPTION 2: display all contacts
def displayinfo():
    # loop through all contacts and print each one
    for contact in contacts:
        print("{}: {}".format(contact, contacts[contact]))

# OPTION 3: search
def search():
    # ask user for name of contact
    contact_name = input("Enter contact name: ")
    # if statement - if contact_name in dictionary, print info, else, no contact found
    if contact_name in contacts:
        print("{}: {}".format(contact_name, contacts[contact_name]))
    else:
        print("No such contact found.")

# OPTION 4: delete contact
def delete():
    # ask user for name of contact
    contact_name = input("Enter name of contact to be deleted: ")
    # if statement, if the contact actually exists, then delete, if not, tell user it doesn't
    if contact_name in contacts:
        # delete contact from dictionary
        del(contacts[contact_name])
        # confirmation of successful contactd deletion
        print("Contact \'{}\' deleted successfully.".format(contact_name))
        # call the write function in order to update the file
        write()
    else:
        print("No such contact found.")

# OPTION 5: quit
def quit_menu():
    print("You have chosen to quit. Goodbye for now!")

# Menu
def menu():
    print("Select an option...")
    menu_choices = '''1 - Add/Update contact...
2 - Display all contacts...
3 - Search...
4 - Delete contact...
5 - Quit...'''
    print(menu_choices)
    print("==============")
    return input("")
    

# --------- end of the functions and variables portion of this program, onto the main program loop!! ---------

# main program loop
read()
while loop:
    number = menu()
    if number == "1":
        addedit()
    elif number == "2":
        displayinfo()
    elif number == "3":
        search()
    elif number == "4":
        delete()
    else:
        quit_menu()
        break
print("==============")
