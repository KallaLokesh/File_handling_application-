import os

def replace_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        data = input("Enter new content: ")
        with open(filename, 'w') as file:
            file.write(data)
        print("File content replaced successfully.")
    else:
        print("File does not exist.")