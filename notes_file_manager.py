print("\n\n\t Welcome To Notes Manager")

print("\n\tThe Functions You Can Use In This Notes Manager Are:\n\n\t1. Add Notes In Your NoteBook\n\t2. Read All Existing Notes In Your NoteBook\n\t3. Delete All Existing Notes In Your NoteBook\n\n")

file = "test_file.txt"

def read():
    try:
        with open("test_file.txt" , "r") as f:
            notes = f.read()
            if notes:
                print("\nYOUR NOTES:\n")
                print(notes)
            else:
                print("NO NOTES FOUND")
    except FileNotFoundError:
        print("There Is No NoteBook")


def write():
    data = input("Add Your Notes: ")
    with open("test_file.txt" , "r") as f:
        f.write("\n" + data + "\n")

    print("Notes Were Added Successfully!")

def delete_notes():
    with open("test_file.txt" , "r") as f:
        f.write("")

    print("Notes Deleted Successfully!")


choice = int(input("Enter The KeyBind To Perform The Function: "))

if choice == 1:
    write()
if choice == 2:
    read()
if choice == 3:
    delete_notes()