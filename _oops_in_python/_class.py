class Employee:
    language = "Py"   # This is a class attribute
    salary = 1200000

pradip= Employee()
pradip.language = "Javascript"  # Instance attributes have more preference than class attributes
print(pradip.language, pradip.salary)

param = Employee()
param.name = "Param"  # This is an instance attributes
print(param.name, param.language, param.salary)


#  Here name is an instance attribute and salary and language are class attributes as they directly belong to the class

