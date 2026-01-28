from functools import reduce
# Map Example
l = [1, 2, 3, 4, 5]

square = lambda x: x*x

sqList = list(map(square, l))
print(sqList)

# Filter Example
def even(n):
    if (n % 2 == 0):
        return True 
    return False

justEven = filter(even, l)
print(list(justEven))


# Reduce Example

def add(a, b):
    return a + b

sum = reduce(add, l)
print(sum)