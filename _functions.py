a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# def add(a, y):
#     return a + y

add = lambda a, b:a + b

sum = add(a, b)
print("Sum is:", sum)