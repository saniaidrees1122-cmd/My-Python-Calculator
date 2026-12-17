contacts = []

def add_contact():
    name = input("Enter your Name: ")
    phone = input("Enter your Phone Number: ")
    email = input("Enter your Email Address: ")

    contact = {
        "Name": name,
        "Phone Number": phone,
        "Email": email
    }

    contacts.append(contact)

    print("Contact added")


def search_contact():
    search_name = input("Enter name to search: ")

    # List comprehension for searching
    matching_contacts = [
        contact for contact in contacts
        if contact["Name"].lower() == search_name.lower()
    ]

    if matching_contacts:
        for contact in matching_contacts:
            print("\nContact Found!")
            print("Name:", contact["Name"])
            print("Phone Number:", contact["Phone Number"])
            print("Email:", contact["Email"])
    else:
        print("No match found")


# Main Menu
while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add a new contact")
    print("2. Search for a contact by name")
    print("3. Close the program")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        print("Program closed. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")