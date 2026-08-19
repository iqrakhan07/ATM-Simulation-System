''' Project 1 - Student Management System

Concepts Used: List, Dictionary, Functions, Loops

Scope of Work :

Add student
View students
Search student by Roll No
Update marks
Delete student
'''

# Student Management System

students = {}

# Add Student
def add_student():
    roll_no = int(input("Enter Roll Number: "))

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    students[roll_no] = {
        "name": name,
        "marks": marks
    }

    print("Student added successfully!")

# View All Students
def view_students():
    if not students:
        print("No students found!")
        return

    print("\n--- Student Records ---")
    for roll_no, details in students.items():
        print(
            f"Roll No: {roll_no}, "
            f"Name: {details['name']}, "
            f"Marks: {details['marks']}"
        )

# Search Student
def search_student():
    roll_no = int(input("Enter Roll Number to Search: "))

    if roll_no in students:
        print("\nStudent Found")
        print("Roll No :", roll_no)
        print("Name    :", students[roll_no]["name"])
        print("Marks   :", students[roll_no]["marks"])
    else:
        print("Student not found!")

# Update Marks
def update_marks():
    roll_no = int(input("Enter Roll Number: "))

    if roll_no in students:
        new_marks = float(input("Enter New Marks: "))
        students[roll_no]["marks"] = new_marks
        print("Marks updated successfully!")
    else:
        print("Student not found!")

# Delete Student
def delete_student():
    roll_no = int(input("Enter Roll Number to Delete: "))

    if roll_no in students:
        del students[roll_no]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Main Menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")
    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            add_student()
        case 2:
            view_students()
        case 3:
            search_student()
        case 4:
            update_marks()
        case 5:
            delete_student()
        case 6:
            print("Thank you!")
            break

        case _:
            print("Invalid Choice!")