from pathlib import Path
import os

def createFile():
    try:
        name = input("Please tell your file name:-")
        path = Path(name)
        if not path.exists():
            with open("data.txt", "w") as file:
                data = input("What you want to write")
                file.write(data)
        else:
            print("Error File already exits")
    except Exception as err:
        print(f"an error occured {err}")


def readFile():
    pass

def updateFile():
    pass

def deleteFile():
    pass


print("Press 1 For Create File:-")
print("Press 2 For Read File:-")
print("Press 1 For Update File:-")
print("Press 1 For Delete File:-")

a = input("Tell a student name")

if a == 1:
    createFile()

if a == 2:
    readFile()

if a == 3:
    updateFile()

if a == 4:
    deleteFile()

# if a == 5:
#     exitFile()

# sname = input("Enter a name: ")
# age = int(input("Enter a Student age: "))
# sclass=input("Enter a Student Class: ")
# rollNum = input("Enter a Roll Number: ")

# while True:
    
#     with open("data.txt", "a") as file:
#         file.write("===== Student Record System =====")
#         file.write(f"Student Name: {sname} \n")
#         file.write(f"Student Age: {age} \n")
#         file.write(f"Student Class: {sclass}")
#         file.write(f"Student Roll Number: {rollNum} \n")
#         file.write("-" * 20 + "\n")
#     print("Data sucessfully added in student record system")

#     break



# # if os.path.exists("data.txt"):
# #     print("File Exits")
# # else:
# #     print("File Not Exist")