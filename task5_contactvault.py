contacts = {}

print("=================================")
print("     SMART CONTACT VAULT")
print("       SK-CONTACT-26")
print("=================================")

while True:

    print("\nCONTACT BOOK MENU")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # ADD CONTACT
    if choice == "1":

        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        contacts[name] = {
            "Phone": phone,
            "Email": email,
            "Address": address
        }

        print("Contact Added Successfully")

    # VIEW CONTACTS
    elif choice == "2":

        if len(contacts) == 0:
            print("No contacts available")

        else:

            print("\nSAVED CONTACTS")

            for name, details in contacts.items():

                print("\nName:", name)
                print("Phone:", details["Phone"])
                print("Email:", details["Email"])
                print("Address:", details["Address"])

    # SEARCH CONTACT
    elif choice == "3":

        search = input("Enter Name to Search: ")

        if search in contacts:

            details = contacts[search]

            print("\nContact Found")
            print("Name:", search)
            print("Phone:", details["Phone"])
            print("Email:", details["Email"])
            print("Address:", details["Address"])

        else:
            print("Contact Not Found")

    # UPDATE CONTACT
    elif choice == "4":

        update = input("Enter Name to Update: ")

        if update in contacts:

            phone = input("Enter New Phone Number: ")
            email = input("Enter New Email: ")
            address = input("Enter New Address: ")

            contacts[update] = {
                "Phone": phone,
                "Email": email,
                "Address": address
            }

            print("Contact Updated Successfully")

        else:
            print("Contact Not Found")

    # DELETE CONTACT
    elif choice == "5":

        delete = input("Enter Name to Delete: ")

        if delete in contacts:

            del contacts[delete]

            print("Contact Deleted Successfully")

        else:
            print("Contact Not Found")

    # EXIT
    elif choice == "6":

        print("Thank You For Using Smart Contact Vault")
        break

    else:
        print("Invalid Choice")