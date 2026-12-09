#iterators

numbers = [10, 20, 30, 40, 50]

x = iter(numbers)

print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))



class CustomRange:
    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

        if step == 0:
            raise ValueError("Step cannot be zero.")

    def __iter__(self):
        return self

    def __next__(self):
        if self.start >= self.stop:
            raise StopIteration
        else:
            current = self.start
            self.start += self.step
            return current

        value = self.current
        self.current += self.step

        return value


#positive step
obj = CustomRange(1, 10, 2)
for num in obj:
    print(num)

#nagative step
obj = CustomRange(10, 1, -2)
for num in obj:
    print(num)

for num in CustomRange(1, 10, 2):
    print(num)


#Generators
def my_generator():
    yield 10
    yield 20
    yield 30
    yield 40

x = my_generator()

print(next(x))
print(next(x))
print(next(x))


#Decorators
def my_decorator(func):

    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")

    return wrapper


@my_decorator
def hello():
    print("Hello Lalit!")


hello()


#Decorator: Log When say_hello() Is Called
def my_decorator(func):

    def wrapper():
        print("Log: say_hello() function is called")
        func()

    return wrapper


@my_decorator
def say_hello():
    print("Hello, Welcome to Python!")


say_hello()