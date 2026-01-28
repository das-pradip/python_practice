class Employee:
    a = 1
    @classmethod  # Whenever we want to get the value of class attribute instead of the instance attribute in the position of cls.a we use @classmethod decorator
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e = Employee()
e.a = 45  # Instance attribute has more preference than the class attributes but here we use @classmethod and which give the preference to class attribute

e.show()