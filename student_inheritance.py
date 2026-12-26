# Creating Parent class
class Person:

    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to display person details
    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating Child class
class Student(Person):

    # Constructor
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Method to display student details
    def display_student(self):
        self.display_person()
        print("Course:", self.course)


# Creating objects
s1 = Student("Sanjana", 20, "BCA")
s2 = Student("Rahul", 21, "BCA")

# Displaying student details
print("Student 1 Details")
s1.display_student()

print("\nStudent 2 Details")
s2.display_student()
