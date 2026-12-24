#defined a file 

file = open("myfile.txt", "r")  # Open a file in read mode
if file.mode == 'r':  # Check if the file is opened in read mode
    contents = file.read()  # Read the contents of the file
    print(contents)  # Print the contents to the console
    file.close()  # Close the file
