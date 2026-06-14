phonebook={}
while True:
    print("/n Phone menu")
    print("1. Add a new contact")
    print("2. Search for a contact")
    print("3. Delete a contact")
    print("4. List all contacts")
    print("5. Exit")
    choice=input("Enter your choice:")
    if choice=='1':
        name=input("Enter name:")
        if name in phonebook:
            print("Contact already exists")
        else:
            phone=int(input("Phone number:"))
            phonebook[name]=phone
            print("Contact added")
    elif choice=='2':
        name=input("Enter contact name to search:")
        if name in phonebook:
            print(f"Name={name}")
            print(f"Phonenumber={phonebook[name]}")
        else:
            print("Contact not found")
    elif choice=='3':
        name=input("Contact name to delete:")
        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("Contact not found")
    elif choice=='4':
        if len(phonebook)=='0':
            print("phonebook is empty")
        else:
            print("\n Contact List")
            for name, phone in phonebook.items():
                print(f"Name: {name} | Phone: {phone}")
    elif choice=='5':
        print("Exit")
        break
    else:
        print("Invalid choice")

