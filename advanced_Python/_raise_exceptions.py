a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

if(b == 0):
    raise ZeroDivisionError("You cannot divide a number by zero.")
else:
    result = a / b
    print("The result is:", result)