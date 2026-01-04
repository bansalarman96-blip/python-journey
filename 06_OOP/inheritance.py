# Inheritance example
# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Child class
class Student(Person):
    def __init__(self, name, age, roll):
        super().__init__(name, age)
        self.roll = roll

    def show_student(self):
        self.show()
        print("Roll No:", self.roll)

s1 = Student("Arman", 18, 101)
s1.show_student()
