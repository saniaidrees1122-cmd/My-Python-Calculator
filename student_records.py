records = {}

while True:
    print("===== Student Records Management System =====")
    print("A - Add Student")
    print("V - View Students")
    print("S - Search Student")
    print("Q - Quit")

    choice = input("Enter your choice: ").lower()

    if choice == "a":
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = input("Enter Marks: ")

        records[roll] = [name, marks]

        print("Student Added Successfully!")

    elif choice == "v":

        if records:
            for roll, details in records.items():
                print("Roll Number:", roll)
                print("Student Name:", details[0])
                print("Marks:", details[1])
        else:
            print("No Records Found!")

    elif choice == "s":

        roll = input("Enter Roll Number to Search: ")
        student = records.get(roll)

        if student:
            print("Roll Number:", roll)
            print("Student Name:", student[0])
            print("Marks:", student[1])
        else:
            print("Not Found")

    elif choice == "q":
        print("Program Closed!")
        break

    else:
        print("Invalid Choice!")