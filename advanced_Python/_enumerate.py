l = [1,2,3,4,5]

# index = 0
# for item in l:
#     print(f"At index {index} the value is {item}")
#     index += 1

# This can be done using enumerate function

for index, item in enumerate(l, start=1):  # start parameter is optional it defines the starting index default is 0
    print(f"At index {index} the value is {item}")