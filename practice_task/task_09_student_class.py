# Task 9: Create a Student class with attributes and methods

class Student:
    college_name = "DevTech IT Solution"  # Class variable

    def __init__(self, student_id, name, course):
        self.student_id = student_id      # Instance variables
        self.name = name
        self.course = course

    def display_details(self):
        print("\n----- STUDENT DETAILS -----")
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("College/Institute:", Student.college_name)

    def update_course(self, new_course):
        self.course = new_course
        print("Course updated successfully.")

student = Student(
    input("Enter student ID: "),
    input("Enter student name: "),
    input("Enter course: ")
)

student.display_details()

new_course = input("\nEnter new course (or press Enter to skip): ").strip()
if new_course:
    student.update_course(new_course)
    student.display_details()
