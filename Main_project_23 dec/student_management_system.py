
import json
import os

# File names
STUDENT_FILE = "students.json"
INTERNSHIP_FILE = "internships.json"
ATTENDANCE_FILE = "attendance.json"
MARKS_FILE = "marks.json"


def load_data(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []


def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def register_student():
    students = load_data(STUDENT_FILE)

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student = {
        "id": student_id,
        "name": input("Enter Student Name: "),
        "age": input("Enter Age: "),
        "email": input("Enter Email: "),
        "phone": input("Enter Phone Number: "),
        "course": input("Enter Course: "),
        "college": input("Enter College Name: ")
    }

    students.append(student)
    save_data(STUDENT_FILE, students)

    print("Student registered successfully!")


def view_students():
    students = load_data(STUDENT_FILE)

    if not students:
        print("No student records found.")
        return

    print("\n--------- STUDENT DETAILS ---------")

    for student in students:
        print("----------------------------------")
        for key, value in student.items():
            print(f"{key.capitalize()}: {value}")


def search_student():
    students = load_data(STUDENT_FILE)

    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            for key, value in student.items():
                print(f"{key.capitalize()}: {value}")
            return

    print("Student not found!")

def update_student():
    students = load_data(STUDENT_FILE)

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Email")
            print("4. Update Phone")
            print("5. Update Course")
            print("6. Update College")

            choice = input("Enter your choice: ")

            fields = {
                "1": "name",
                "2": "age",
                "3": "email",
                "4": "phone",
                "5": "course",
                "6": "college"
            }

            if choice in fields:
                field = fields[choice]
                student[field] = input(f"Enter new {field}: ")

                save_data(STUDENT_FILE, students)
                print("Student updated successfully!")
            else:
                print("Invalid choice!")

            return

    print("Student not found!")


def delete_student():
    students = load_data(STUDENT_FILE)

    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_data(STUDENT_FILE, students)

            for filename in [INTERNSHIP_FILE, ATTENDANCE_FILE, MARKS_FILE]:
                records = load_data(filename)
                records = [
                    record for record in records
                    if record["student_id"] != student_id
                ]
                save_data(filename, records)

            print("Student deleted successfully!")
            return

    print("Student not found!")


def register_internship():
    students = load_data(STUDENT_FILE)
    internships = load_data(INTERNSHIP_FILE)

    student_id = input("Enter Student ID: ")

    if not any(s["id"] == student_id for s in students):
        print("Student not found!")
        return

    internship = {
        "student_id": student_id,
        "company": input("Enter Company Name: "),
        "role": input("Enter Internship Role: "),
        "duration": input("Enter Duration: "),
        "status": "Registered"
    }

    internships.append(internship)
    save_data(INTERNSHIP_FILE, internships)

    print("Internship registered successfully!")

def manage_attendance():
    students = load_data(STUDENT_FILE)
    attendance = load_data(ATTENDANCE_FILE)

    student_id = input("Enter Student ID: ")

    if not any(s["id"] == student_id for s in students):
        print("Student not found!")
        return

    date = input("Enter Date (DD-MM-YYYY): ")
    status = input("Enter Attendance (Present/Absent): ").capitalize()

    if status not in ["Present", "Absent"]:
        print("Invalid attendance status!")
        return

    attendance.append({
        "student_id": student_id,
        "date": date,
        "status": status
    })

    save_data(ATTENDANCE_FILE, attendance)

    print("Attendance recorded successfully!")


def manage_marks():
    students = load_data(STUDENT_FILE)
    marks = load_data(MARKS_FILE)

    student_id = input("Enter Student ID: ")

    if not any(s["id"] == student_id for s in students):
        print("Student not found!")
        return

    subject = input("Enter Subject Name: ")

    try:
        score = float(input("Enter Marks Obtained: "))
        total = float(input("Enter Total Marks: "))

        if total <= 0 or score < 0 or score > total:
            print("Invalid marks!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    percentage = (score / total) * 100

    marks.append({
        "student_id": student_id,
        "subject": subject,
        "obtained_marks": score,
        "total_marks": total,
        "percentage": round(percentage, 2)
    })

    save_data(MARKS_FILE, marks)

    print(f"Marks recorded successfully!")
    print(f"Percentage: {percentage:.2f}%")


def view_internships():
    internships = load_data(INTERNSHIP_FILE)

    if not internships:
        print("No internship records found.")
        return

    for internship in internships:
        print(internship)

def view_attendance():
    attendance = load_data(ATTENDANCE_FILE)

    if not attendance:
        print("No attendance records found.")
        return

    for record in attendance:
        print(record)

def view_marks():
    marks = load_data(MARKS_FILE)

    if not marks:
        print("No marks records found.")
        return

    for record in marks:
        print(record)


def main():

    while True:

        print("\n====================================")
        print(" STUDENT & INTERNSHIP MANAGEMENT")
        print("====================================")

        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Register Internship")
        print("7. Manage Attendance")
        print("8. Manage Marks")
        print("9. View Internship Records")
        print("10. View Attendance")
        print("11. View Marks")
        print("12. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            register_internship()

        elif choice == "7":
            manage_attendance()

        elif choice == "8":
            manage_marks()

        elif choice == "9":
            view_internships()

        elif choice == "10":
            view_attendance()

        elif choice == "11":
            view_marks()

        elif choice == "12":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")
if __name__ == "__main__":
    main()
