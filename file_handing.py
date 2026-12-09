#READ
file = open("file_handing.txt", "r")

data = file.read()

print(data)

file.close()

#write
with open("file_handing.txt", "w") as file:
    file.write("Hello Lalit!")
    file.write("\nWelcome to Python File Handling.")

print("Data written successfully")

#append
with open("file_handing.txt", "a") as file:
    file.write("\nHello Lalit!")
    file.write("\nI am learning Python.")

print("Data appended successfully")

#read the binary mode
with open("file_handing.txt", "rb") as file:
    data = file.read()
    print(data)


data = b"Hello Python"

with open("demo.bin", "wb") as file:
    file.write(data)

print("File created successfully")

#r+ mode
with open("file_handing.txt", "r+") as file:

    data = file.read()
    print("Old Data:")
    print(data)

    file.seek(0)

    file.write("Hello Python")

    file.seek(0)

    print("\nUpdated Data:")
    print(file.read())


#Shallow Copy
import copy

list1 = [[1, 2, 3], [4, 5, 6]]

list2 = copy.copy(list1)

print("Original List:", list1)
print("Copied List:", list2)

list2[0][0] = 100

print("After modification:")
print("Original List:", list1)
print("Copied List:", list2)