contacts={}

while True:
    print("\n --- Contact Book ---")
    print("1. Add  contact")
    print("2. View contact")
    print("3. Delete contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name=input("Enter contact name")
        phone_no=input("Enter contact phone number")
        contacts[name] = phone_no
        print("Contact added")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts added")
        else:
            print("Your contacts are: ")
            for name in contacts:
                print(name," : ",contacts[name])
    elif choice == "3":
        search=input("Enter the name to search: ")
        if search in contacts:
            print("Phone Number: ",contacts[search])
        else:
            print("Contact not found")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
