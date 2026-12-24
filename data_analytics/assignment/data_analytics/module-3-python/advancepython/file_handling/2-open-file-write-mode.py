# write in a file

with open("myfile1.txt", "w") as file:  # Open a file in write mode
    if file.mode == 'w':  # Check if the file is opened in write mode
        file.write("Hello, this is a test file.\n")  # Write to the file
        file.write("This is the second line.\n")  # Write another line
        print("Data written to the file successfully.")  # Print confirmation message