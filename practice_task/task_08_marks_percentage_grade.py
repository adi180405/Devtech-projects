# Task 8: Calculate student marks, percentage and grade

def calculate_result(marks, total_marks_per_subject=100):
    if not marks:
        raise ValueError("At least one subject mark is required.")

    for mark in marks:
        if mark < 0 or mark > total_marks_per_subject:
            raise ValueError("Each mark must be between 0 and 100.")

    obtained = sum(marks)
    maximum = len(marks) * total_marks_per_subject
    percentage = (obtained / maximum) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return obtained, percentage, grade

try:
    number_of_subjects = int(input("How many subjects? "))
    if number_of_subjects <= 0:
        raise ValueError("Number of subjects must be positive.")

    marks = []
    for i in range(number_of_subjects):
        mark = float(input(f"Enter marks for subject {i + 1}: "))
        marks.append(mark)

    total, percentage, grade = calculate_result(marks)
    print("\nTotal marks:", total, "/", number_of_subjects * 100)
    print(f"Percentage: {percentage:.2f}%")
    print("Grade:", grade)
except ValueError as error:
    print("Invalid input:", error)
