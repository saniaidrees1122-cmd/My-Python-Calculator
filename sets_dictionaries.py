# Python Sets Practice

students = {"Ali", "Sara", "Ahmed", "Sara"}

print("Students Set:")
print(students)

# Add new student
students.add("Ayesha")
print("After Adding:")
print(students)

# Remove student
students.remove("Ali")
print("After Removing:")
print(students)

# Total students
print("Total Students:", len(students))


# Python Dictionary Practice

student = {
    "name": "Sara",
    "age": 24,
    "city": "Jhelum",
    "course": "Python"
}

print("\nStudent Record:")
print(student)

# Access values
print("Name:", student["name"])
print("Age:", student["age"])

# Add new information
student["grade"] = "A"

# Update information
student["age"] = 25

print("\nUpdated Student Record:")
print(student)

# Display all keys and values
print("Keys:", student.keys())
print("Values:", student.values())