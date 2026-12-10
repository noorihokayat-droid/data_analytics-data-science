import json
import os
# create a file 
FILE = "students.json"

# to set password for the app using file handling
def set_password():
    if os.path.exists("password.txt"):
        with open("password.txt", "r") as f:
            password = int(f.read())
    else:
        password = 1234
        with open("password.txt", "w") as f:
            f.write(str(password))
    
    user_password = int(input("Enter password to access the app: "))
    if user_password == password:
        print("Access granted.")
        return True
    else:
        print("Access denied.")
        return False


# load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# save_data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data,f, indent=4)

#update password
def update_password():
    if os.path.exists("password.txt"):
        with open("password.txt", "r") as f:
            password = int(f.read())
    else:
        password = 1234
        with open("password.txt", "w") as f:
            f.write(str(password))
    
    user_password = int(input("Enter current password to update: "))
    if user_password == password:
        new_password = int(input("Enter new password: "))
        with open("password.txt", "w") as f:
            f.write(str(new_password))
        print("Password updated successfully.")
    else:
        print("Incorrect current password. Password not updated.")


#create a function to add student
def add_student():
    students = load_data()
    sid =int(input("Enter student ID: "))
    if any(student["id"] == sid for student in students):
        print("this student id already exists.")
        return 
    
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    gender = input("Enter student gender: ")
    course = input("Enter student course: ")
    grade = input("Enter student grade: ")

    # add studeents in json file
    students.append({
        "id": sid,
        "name": name,
        "age": age,
        "gender": gender,
        "course": course,
        "grade": grade
    })
    #save data in json file
    save_data(students)
    print("Student  data added successfully!!!")

#create a function to display students
def display_students():
    students=load_data()
    for s in students:
        print(s)

#create a function to search student
def search_student():
    students=load_data()
    sid=int(input("Enter student id to search: "))
    for s in students:
        if s["id"]==sid:
            print(s)
            return
    print("Student not found.")

#create a function to update student
def update_student():
    students=load_data()
    sid=int(input("Enter student id to update: "))
    for s in students:
        if s["id"]==sid:
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            gender = input("Enter student gender: ")
            course = input("Enter student course: ")
            grade = input("Enter student grade: ")

            s["name"]=name
            s["age"]=age
            s["gender"]=gender
            s["course"]=course
            s["grade"]=grade

            save_data(students)
            print("Student data updated successfully!!!")
            return
    print("Student not found.")

#create a function to delete student
def delete_student():
    students=load_data()
    sid=int(input("Enter student id to delete: "))
    for s in students:
        if s["id"]==sid:
            students.remove(s)
            save_data(students)
            print("Student data deleted successfully!!!")
            return
    print("Student not found.")

# password check
if not set_password():
    exit() 

#case based app
while True:
    print("===============================")
    print("=========student management system=========")
    print("===============================")

    print("press 1: Add student")
    print("press 2: View students")
    print("press 3: Search student")
    print("press 4: Update student")
    print("press 5: Delete student")
    print("press 6: Update password")
    print("press 7: Exit")

    choice = int(input("Enter your choice: "))

    if choice==1:
        add_student()
    elif choice==2:
        display_students()
    elif choice==3:
        search_student()
    elif choice==4:
        update_student()
    elif choice==5:
        delete_student()
    elif choice==6 : 
        update_password() 
    elif choice==7:
        print("Thank you for using the student management system.")
        break 
    else:
        print("Invalid choice. Please try again.")

