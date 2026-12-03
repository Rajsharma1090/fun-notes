from pathlib import Path


def createfile():
    try:
        path = Path(input("Please tell your file name: "))
        if path.exists():
            print("Error: file name already exists")
            return

        data = input("What do you want to write? ")
        path.write_text(data)
        print("File created successfully")
    except Exception as err:
        print("An error occurred: {}".format(err))


def readfile():
    try:
        path = Path(input("Please tell your file name: "))
        if not path.is_file():
            print("Error: no such file exists")
            return

        content = path.read_text()
        print(f"Your file content is:\n{content}")
    except Exception as err:
        print("An error occurred: {}".format(err))


def updatefile():
    try:
        path = Path(input("Please tell your file name: "))
        if not path.is_file():
            print("Error: no such file exists")
            return

        print("Operations")
        print("1. Rename the file")
        print("2. Append content")
        print("3. Overwrite the file")
        choice = input("Enter your option: ")

        if choice == "1":
            new_path = Path(input("Tell your new file name: "))
            if new_path.exists():
                print("File already exists")
            else:
                path.rename(new_path)
                print("Renamed successfully")
        elif choice == "2":
            data = input("What do you want to append? ")
            with path.open("a") as fs:
                fs.write("\n" + data)
            print("Successfully appended")
        elif choice == "3":
            data = input("What do you want to overwrite with? ")
            path.write_text(data)
            print("Successfully overwritten")
        else:
            print("Invalid option")
    except Exception as err:
        print("An error occurred: {}".format(err))


def deletefile():
    try:
        path = Path(input("Please tell your file name: "))
        if not path.is_file():
            print("Error: no such file exists")
            return

        path.unlink()
        print("File deleted successfully")
    except Exception as err:
        print("An error occurred: {}".format(err))


print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

choice = input("Tell your response: ")

if choice == "1":
    createfile()
elif choice == "2":
    readfile()
elif choice == "3":
    updatefile()
elif choice == "4":
    deletefile()
else:
    print("Invalid option")
