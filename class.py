class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

# Creating objects
car1 = Car("BMW", "Black")
car2 = Car("Audi", "White")
car3 = Car("Tesla", "Red")

print(car1.brand, car1.color)
print(car2.brand, car2.color)
print(car3.brand, car3.color)
