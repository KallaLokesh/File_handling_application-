def create_file():
    filename = input("Enter file name: ")
    try:
        with open(filename, 'x'):
            print("File created successfully.")
    except FileExistsError:
        print("File already exists.")