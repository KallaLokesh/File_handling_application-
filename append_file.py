import os

def append_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        data = input("Enter content to append: ")
        with open(filename, 'a') as file:
            file.write("\n" + data)
        print("Data appended successfully.")
    else:
        print("File does not exist.")