from sys import getsizeof

x = input("Enter a value: ")

print("Data Type:", type(x))
print("Memory Address:", id(x))
print("Size in bytes:", getsizeof(x))
