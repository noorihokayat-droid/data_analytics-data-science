file=open("employee_data.txt","w")
if file.mode == 'w':
    file.write("Name, Age, Department\n")
    file.write("John Doe, 30, Sales\n")
    file.write("Jane Smith, 25, Marketing\n")
    file.write("Sam Brown, 28, IT\n")
file.close()