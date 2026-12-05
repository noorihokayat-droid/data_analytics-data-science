import json

file = open("students.json", "r")
if file.mode == 'r':
    data = json.load(file)  # Load the JSON data from the file into a Python dictionary
    print(data)  # Print the loaded data
    print("name:", data["name"])
    print("Data read from students.json successfully.")