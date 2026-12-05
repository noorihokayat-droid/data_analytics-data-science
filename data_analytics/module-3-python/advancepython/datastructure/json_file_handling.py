# json stand fot JavaScript Object Notation
# json is in document format and used to store data and exchange data between server and client
# json is raw data format and it is human readable
# json is used for api calling and data transfer between server and client

import json
student = {
    "id": 1,
    "name": "noori",
    "age": 21,
    "salary": 50000,
    "department": "Computer Science",
    "skills": ["Python", "Java", "C++"]
}

with open("students.json", "w") as file:
    json.dump(student, file, indent=4)  # Write the dictionary to the JSON file with indentation
    print("Data written to students.json successfully.")

# Convert the dictionary to a JSON string
# json_string = json.dumps(student)
# print(json_string)