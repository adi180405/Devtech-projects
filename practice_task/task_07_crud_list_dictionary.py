# Task 7: CRUD operations using a list and dictionaries

students = []

def add_student():
    student_id = input("Enter student ID: ").strip()
    if any(student["id"] == student_id for student in students):
        print("A student with this ID already exists.")
        return

    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()

    students.append({"id": student_id, "name": name, "course": course})
    print("Student added successfully.")

def view_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print(student)

def update_student():
    student_id = input("Enter student ID to update: ").strip()
    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter new name: ").strip()
            student["course"] = input("Enter new course: ").strip()
            print("Student updated successfully.")
            return
    print("Student not found.")

def delete_student():
    student_id = input("Enter student ID to delete: ").strip()
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully.")
            return
    print("Student not found.")

while True:
    print("\n--- STUDENT CRUD MENU ---")
    print("1. Add  2. View  3. Update  4. Delete  5. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Program closed.")
        break
    else:
        print("Invalid choice. Please try again.")
