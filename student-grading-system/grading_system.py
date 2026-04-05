import statistics

USERNAME = "Rakul"
PASSWORD = "1234"


students = {}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    return username == USERNAME and password == PASSWORD

def add_student():
    name = input("Enter student name: ")
    grades = []

    n = int(input("How many subjects? "))
    for i in range(n):
        grade = float(input(f"Enter grade {i+1}: "))
        grades.append(grade)

    students[name] = grades
    print("student added successfully!\n")

def remove_student():
    name = input("Enter student name to remove: ")
    if name in students:
        del students[name]
        print("student removed!\n")
    else:
        print("student not found!\n")

def calculate_average():
    name = input("enter student name: ")
    if name in students:
        avg = statistics.mean(students[name])
        print("Average:", avg, "\n")
    else:
        print("Student not found!\n")

def menu():
    while True:
        print("1. Enter Grades")           
        print("2. Remove The Student ")  
        print("3. Student Average")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            calculate_average()
        elif choice == "4":
              break
        else:
            print("Invalid choice\n")

if login():
    menu()
else:
    print("Access denied")                  
                                                 

