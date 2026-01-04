# Single Inheritance
class A:
    def showA(self):
        print("Class A")

class B(A):
    def showB(self):
        print("Class B")

# Multilevel Inheritance
class C(B):
    def showC(self):
        print("Class C")

obj = C()
obj.showA()
obj.showB()
obj.showC()

# Multiple Inheritance

class Father:
    def skill(self):
        print("Father skill")

class Mother:
    def hobby(self):
        print("Mother hobby")

class Child(Father, Mother):
    def show(self):
        print("Child class")

c = Child()
c.skill()
c.hobby()
c.show()
