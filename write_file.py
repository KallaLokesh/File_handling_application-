import os

def write_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        data = input("Enter content to write: ")
        with open(filename, 'w') as file:
            file.write(data)
        print("Data written successfully.")
    else:
        print("File does not exist.")