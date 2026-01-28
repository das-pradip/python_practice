class Employee:
    language = "Py"   # This is a class attribute
    salary = 1200000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():   # it does not need any self(pradip object) because we mention this is a @staticmethod
        print("Good morning")


pradip= Employee()
pradip.greet()
pradip.getInfo()
# Employee.getInfo(pradip)

