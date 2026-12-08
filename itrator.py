class MyNumbers:

    def __iter__(self):
        self.x = 1
        return self

    def __next__(self):
        if self.x <= 5:
            value = self.x
            self.x += 1
            return value
        else:
            raise StopIteration

myclass = MyNumbers()

myiter = iter(myclass)

print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
