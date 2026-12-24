# Task 11: Store and retrieve student records using file handling
# This program uses a text file and supports write, append and read.

FILE_NAME = "student_records.txt"

def add_record():
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    course = input("Enter course: ")

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{student_id},{name},{course}\n")
    print("Record saved.")

def view_records():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            content = file.read()
            if content:
                print("\n----- SAVED STUDENT RECORDS -----")
                print(content)
            else:
                print("The file is empty.")
    except FileNotFoundError:
        print("No records file exists yet. Add a record first.")

def replace_all_records():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write("STUDENT_ID,NAME,COURSE\n")
    print("File created/reset with a header. Existing records were overwritten.")

while True:
    print("\n1. Add record  2. View records  3. Create/reset file  4. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        add_record()
    elif choice == "2":
        view_records()
    elif choice == "3":
        replace_all_records()
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
