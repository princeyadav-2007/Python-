class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student Name: {self.name}"

s1 = Student("Prince")

print(s1)
class School:
    def __init__(self, students):
        self.students = students

    def __len__(self):
        return len(self.students)

s1 = School(["Prince", "Rahul", "Aman"])

print(len(s1))
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(10)
n2 = Number(20)

print(n1 + n2)
class Student:
    def __del__(self):
        print("Object Destroyed")

s1 = Student()

del s1
class Student:
    def __str__(self):
        return "Hello Prince"

    def __repr__(self):
        return "Student()"

s1 = Student()

print(str(s1))
print(repr(s1))
