
b = 20

def a():
    global b   # global keyword modifies the global variable inside function
    b = 10
    print(b)


a()
print(b)