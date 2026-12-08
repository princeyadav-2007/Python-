class Father:
    def show(self):
        print("Father Class")

class Son(Father):
    def show(self):
        super().show()
        print("Son Class")

obj = Son()

obj.show()
class Parent:
    def show(self):
        print("Parent Method")

class Child(Parent):
    def show(self):
        print("Child Method")

obj = Child()
obj.show()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def show_student(self):
        self.show_details()
        print("Course:", self.course)

s1 = Student("Prince", 21, "Python")

s1.show_student()
