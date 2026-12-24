# Task 13: Menu-driven application using functions and loops
# A simple student management application using a list of dictionaries.

students = []

def register_student():
    student_id = input("Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(student["id"] == student_id for student in students):
        print("This student ID already exists.")
        return

    name = input("Student name: ").strip()
    course = input("Course: ").strip()

    students.append({
        "id": student_id,
        "name": name,
        "course": course
    })
    print("Registration successful.")

def display_students():
    if not students:
        print("No student records available.")
        return

    print("\nID\tNAME\tCOURSE")
    print("-" * 40)
    for student in students:
        print(f'{student["id"]}\t{student["name"]}\t{student["course"]}')

def search_student():
    student_id = input("Enter student ID to search: ").strip()
    for student in students:
        if student["id"] == student_id:
            print("Student found:", student)
            return
    print("Student not found.")

def delete_student():
    student_id = input("Enter student ID to delete: ").strip()
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted.")
            return
    print("Student not found.")

def main():
    while True:
        print("\n===== STUDENT MANAGEMENT MENU =====")
        print("1. Register student")
        print("2. View all students")
        print("3. Search student by ID")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Thank you for using the application.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
