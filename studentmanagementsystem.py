import os

FILE_NAME = "students.txt"


# -------------------- Backend --------------------

def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    student_class = input("Enter Class: ")
    roll = input("Enter Roll Number: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{roll},{name},{age},{student_class}\n")

    print("\nStudent Added Successfully!\n")


def view_students():
    if not os.path.exists(FILE_NAME):
        print("No Records Found.\n")
        return

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    if len(data) == 0:
        print("No Students Found.\n")
        return

    print("\n------ Student Records ------")

    for line in data:
        roll, name, age, student_class = line.strip().split(",")

        print(f"""
Roll : {roll}
Name : {name}
Age  : {age}
Class: {student_class}
-------------------------
""")


def search_student():
    search = input("Enter Roll Number: ")

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:

            roll, name, age, student_class = line.strip().split(",")

            if roll == search:
                print("\nStudent Found\n")
                print(f"Name : {name}")
                print(f"Age : {age}")
                print(f"Class : {student_class}")
                found = True
                break

    if not found:
        print("Student Not Found.\n")


def update_student():

    roll_search = input("Enter Roll Number: ")

    updated_data = []

    found = False

    with open(FILE_NAME, "r") as file:

        for line in file:

            roll, name, age, student_class = line.strip().split(",")

            if roll == roll_search:

                print("Enter New Data")

                name = input("New Name: ")
                age = input("New Age: ")
                student_class = input("New Class: ")

                found = True

            updated_data.append(f"{roll},{name},{age},{student_class}\n")

    with open(FILE_NAME, "w") as file:
        file.writelines(updated_data)

    if found:
        print("Student Updated Successfully.\n")
    else:
        print("Student Not Found.\n")


def delete_student():

    roll_search = input("Enter Roll Number: ")

    new_data = []

    found = False

    with open(FILE_NAME, "r") as file:

        for line in file:

            roll, name, age, student_class = line.strip().split(",")

            if roll == roll_search:
                found = True
                continue

            new_data.append(line)

    with open(FILE_NAME, "w") as file:
        file.writelines(new_data)

    if found:
        print("Student Deleted Successfully.\n")
    else:
        print("Student Not Found.\n")


def count_students():

    if not os.path.exists(FILE_NAME):
        print("0 Students")
        return

    with open(FILE_NAME, "r") as file:
        total = len(file.readlines())

    print(f"\nTotal Students : {total}\n")


# -------------------- Frontend --------------------

while True:

    print("""
========= Student Management System =========

1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Count Students
7. Exit

""")

    choice = input("Enter Choice: ")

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
        count_students()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice\n")