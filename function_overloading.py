#first product()
def product(a,b):
    p = a*b
    print(p)

#second product()    
def product(a,b,c):
    p = a*b*c
    print(p)

product(4,5,6)


def product(*args):
    p = 1

    for i in args:
        p = p * i

    print(p)

product(4, 5)
product(4, 5, 6)
product(2, 3, 4, 5)