d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
# merged_dict = {**d1, **d2}
merged_dict = d1 | d2
print(merged_dict)  # Output: {'a': 1, 'b': 3, 'c': 4}