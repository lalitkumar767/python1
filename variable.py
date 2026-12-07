# L – Local
# E – Enclosing
# G – Global
# B – Built-in
#Local Variables -- created inside a funx. & only be used inside that funx
def demo():
    x = 10
    print(x)

demo()


#Global Variables -- created outside all func. whole program can read it
x = 30

def demo():
    print(x)

demo()

x = 10      #global variable
def test():
    x = 99      #new local variable
    print("inside function:",x)
test()
print("outside function:",x)


count = 0
def add():
    global count
    count = count + 1

add()
add()
print(count)

#global keyword
count = 0

def add():
    global count
    count = count + 1
    print("Inside function:", count)

add()
add()
add()

print("Outside function:", count)


#Nested Function

def outer():
    msg = "Hi from outer"
    def inner():
        print(msg)
    inner()

outer()

