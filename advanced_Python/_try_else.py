try:
    a = int(input("Enter a number: "))
    print(a)
except Exception as e:
    print("Value Error occurred:", e)

else:  
    print("No exceptions occurred. The number is:", a)  # else is execute if try block is successful