def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))


#lambda function
people = [
    ("Lalit", 21),
    ("KAVITA", 19),
    ("Aman", 20),
    ("Priya", 22),
    ("Rohit", 25)
]

print(people)

result = sorted(people, key=lambda x: x[1])

print(result)

result = sorted(people, key=lambda x: x[0])

print(result)

result = list(filter(lambda x: x[1] > 21, people))

print(result)

result = list(map(lambda x: x[0], people))

print(result)