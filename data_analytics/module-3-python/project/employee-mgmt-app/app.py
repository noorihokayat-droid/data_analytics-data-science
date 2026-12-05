# employee management app

import json
import os

#create a file to store employee data
FILE = 'employees.json'

#load employee data from file
def load_data():
    if os.path.exists(FILE):
        with open(FILE, 'r') as f:
            return json.load(f)
    return []

#save employee data to file
def save_data(data):
    with open(FILE, 'w') as f:
        json.dump(data, f, indent=4)

#create a function to add employee
def add_employee():
   employee=load_data()
   eid=int(input("Enter employee id: "))
   if any(emp['id'] == eid for emp in employee):
       print("Employee with this ID already exists.")
       return

   name = input("Enter employee name: ")
   age = int(input("Enter employee age: "))
   gender = input("Enter employee gender: ")
   department = input("Enter employee department: ")
   salary = float(input("Enter employee salary: "))
   new_employee = {
       "id": eid,
       "name": name,
       "age": age,
       "gender": gender,
       "department": department,
       "salary": salary
   }
   employee.append(new_employee)
   save_data(employee)

#create a function to view all employees
def view_employees():
    employee=load_data()
    for emp in employee:
        print(emp)

#create a function to search employee
def search_employee():
    employee=load_data()
    eid=int(input("Enter employee id to search: "))
    for emp in employee:
        if emp['id'] == eid:
            print(emp)
            return
    print("Employee not found.")
    

#create a function to update employee
def update_employee():
    employee=load_data()
    eid=int(input("Enter employee id to update: "))
    for emp in employee:
        if emp['id'] == eid:
            print("Employee found. Please enter new details:")
            emp['name'] = input("Enter employee name: ")
            emp['age'] = int(input("Enter employee age: "))
            emp['gender'] = input("Enter employee gender: ")
            emp['department'] = input("Enter employee department: ")
            emp['salary'] = float(input("Enter employee salary: "))
            save_data(employee)
            print("Employee updated successfully.")
            return
    print("Employee not found.")

#create a function to delete employee
def delete_employee():
    employee=load_data()
    eid=int(input("Enter employee id to delete: "))
    for emp in employee:
        if emp['id'] == eid:
            employee.remove(emp)
            save_data(employee)
            print("Employee deleted successfully.")
            return
    print("Employee not found.")

# CASE BASED APP

while True:
    print("======================================")
    print("======Employee Management App=======")
    print("======================================")

    print("press 1 to add employee")
    print("press 2 to view all employees")
    print("press 3 to search employee")
    print("press 4 to update employee")
    print("press 5 to delete employee")
    print("press 6 to exit")

    choice =int(input("Enter your choice: "))
    if choice == 1:
        add_employee()
    elif choice == 2:
        view_employees()
    elif choice == 3:
        search_employee()
    elif choice == 4:
        update_employee()
    elif choice == 5:
        delete_employee()
    elif choice == 6:
        print("Thank you for using the Employee Management App!")
        break
    else:
        print("Invalid choice. Please try again.")