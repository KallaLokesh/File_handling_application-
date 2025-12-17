import os

def read_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            print("\n--- File Content ---")
            print(file.read())
    else:
        print("File does not exist.")