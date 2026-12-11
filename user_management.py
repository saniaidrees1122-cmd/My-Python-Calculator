users = []

def add_user():
    name = input("Enter user name: ")
    email = input("Enter user email: ")
    age = input("Enter user age: ")

    user = {
        "name": name,
        "email": email,
        "age": age
    }

    users.append(user)
    print("User added successfully!")


def view_users():
    if not users:
        print("No users found.")
    else:
        print("\n--- All Users ---")
        for index, user in enumerate(users, start=1):
            print(f"\nUser {index}")
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("Age:", user["age"])


def search_user():
    name = input("Enter name to search: ")

    for user in users:
        if user["name"].lower() == name.lower():
            print("User Found!")
            print(user)
            return

    print("User not found.")


def update_user():
    name = input("Enter name to update: ")

    for user in users:
        if user["name"].lower() == name.lower():
            user["email"] = input("Enter new email: ")
            user["age"] = input("Enter new age: ")
            print("User updated successfully!")
            return

    print("User not found.")


def delete_user():
    name = input("Enter name to delete: ")

    for user in users:
        if user["name"].lower() == name.lower():
            users.remove(user)
            print("User deleted successfully!")
            return

    print("User not found.")


while True:
    print("\n===== USER MANAGEMENT SYSTEM =====")
    print("1. Add User")
    print("2. View Users")
    print("3. Search User")
    print("4. Update User")
    print("5. Delete User")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_user()
    elif choice == "2":
        view_users()
    elif choice == "3":
        search_user()
    elif choice == "4":
        update_user()
    elif choice == "5":
        delete_user()
    elif choice == "6":
        print("Thank you for using User Management System!")
        break
    else:
        print("Invalid choice! Try again.")