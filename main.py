from create_file import create_file
from write_file import write_file
from replace_file import replace_file
from append_file import append_file
from read_file import read_file
from rename_file import rename_file
from delete_file import delete_file

while True:
    print("\n===== FILE HANDLING APPLICATION =====")
    print("1. Create File")
    print("2. Write File")
    print("3. Replace File")
    print("4. Append File")
    print("5. Read File")
    print("6. Rename File")
    print("7. Delete File")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == '1':
        create_file()
    elif choice == '2':
        write_file()
    elif choice == '3':
        replace_file()
    elif choice == '4':
        append_file()
    elif choice == '5':
        read_file()
    elif choice == '6':
        rename_file()
    elif choice == '7':
        delete_file()
    elif choice == '8':
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")