class salary:
    def __init__(self,name,salary,bonus):
        self.name = name
        self.salary = salary
        self.bonus = bonus

    def celebrate_birthday(self):
        self.salary += bonus
        print(f"Happy birthday! Your Salary is {self.salary}\n and bonus is {self.bonus}")
nam = input("Enter your name: ")
salary1 = int(input("Enter salary: "))
bonus = int(input("Enter bonus"))

p1 = salary(nam, salary1,bonus)
p1.celebrate_birthday()
p1.celebrate_birthday()
