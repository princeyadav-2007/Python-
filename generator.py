def numbers():
    yield 10
    yield 20
    yield 30

x = numbers()

print(next(x))
print(next(x))
print(next(x))
def demo():
    print("Hello")
    yield 1

    print("Welcome")
    yield 2

    print("Python")
    yield 3

x = demo()
for i in demo():
    print(i)

print(next(x))
print(next(x))
print(next(x))
def numbers():
    for i in range(1000):
        yield i

for num in numbers():
    print(num)
