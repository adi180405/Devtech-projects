# Task 10: Demonstrate inheritance and polymorphism

class Person:
    def __init__(self, name):
        self.name = name

    def show_role(self):
        print(self.name, "is a person.")

class Student(Person):  # Student inherits from Person
    def show_role(self):  # Method overriding: polymorphism
        print(self.name, "is a student.")

class Intern(Person):  # Intern also inherits from Person
    def show_role(self):  # Same method, different behaviour
        print(self.name, "is an intern.")

people = [
    Student("Aarav"),
    Intern("Riya"),
    Person("Karan")
]

for person in people:
    person.show_role()
