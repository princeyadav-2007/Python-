class myclass:
    name = "Prince"
    age = 19

    def learn(self , name):
        print("Hello world my name is ",name)

name=input("Enter name :")
p1 = myclass()
print(p1.name)
print(p1.age)
p1.learn(name)
