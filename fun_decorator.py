def my_decorator(func):

    def wrapper():
        print("Before function")

       

        print("After function")
        func()

    return wrapper

def hello():
    print("Hello Prince")


result = my_decorator(hello)

result()
