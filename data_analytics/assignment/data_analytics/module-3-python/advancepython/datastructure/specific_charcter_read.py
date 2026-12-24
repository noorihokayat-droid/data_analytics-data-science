#specific charcter read
file = open("hi1.txt","r")
content = file.read(5)  # Read first 5 characters
file.close()
print(content)