
print("===== STUDENT RECORD MANAGEMENT SYSTEM =====")


def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    with open("student.txt", "a") as file:
        file.write(f"{roll}|{name}|{course}\n")

    print("Student added successfully!")


def view_students():
    print("\n===== ALL STUDENTS =====")

    try:
        with open("student.txt", "r") as file:
            records = file.readlines()

        if not records:
            print("No records found.")
            return

        for line in records:
            roll, name, course = line.strip().split("|")
            print("Roll Number:", roll)
            print("Name:", name)
            print("Course:", course)
            print("-------------------")

    except FileNotFoundError:
        print("No student records found.")


def search_student():
    search_roll = input("Enter Roll Number: ")

    try:
        with open("student.txt", "r") as file:
            for line in file:
                roll, name, course = line.strip().split("|")

                if roll == search_roll:
                    print("Student Found!")
                    print("Name:", name)
                    print("Course:", course)
                    return

        print("Student not found!")

    except FileNotFoundError:
        print("No student records found.")


def update_student():
    search_roll = input("Enter Roll Number to Update: ")

    try:
        with open("student.txt", "r") as file:
            records = file.readlines()

        found = False

        with open("student.txt", "w") as file:
            for line in records:
                roll, name, course = line.strip().split("|")

                if roll == search_roll:
                    name = input("Enter New Name: ")
                    course = input("Enter New Course: ")
                    found = True

                file.write(f"{roll}|{name}|{course}\n")

        if found:
            print("Student updated successfully!")
        else:
            print("Student not found!")

    except FileNotFoundError:
        print("No student records found.")


def delete_student():
    search_roll = input("Enter Roll Number to Delete: ")

    try:
        with open("student.txt", "r") as file:
            records = file.readlines()

        found = False

        with open("student.txt", "w") as file:
            for line in records:
                roll, name, course = line.strip().split("|")

                if roll == search_roll:
                    found = True
                    continue

                file.write(line)

        if found:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    except FileNotFoundError:
        print("No student records found.")


while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Record System!")
        break

    else:
        print("Invalid choice!")
