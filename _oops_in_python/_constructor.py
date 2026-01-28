class Employee:
    language = "Py"   # This is a class attribute
    salary = 1200000

    def __init__(self, name, salary, language):  # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():   # it does not need any self(pradip object) because we mention this is a @staticmethod
        print("Good morning")


pradip= Employee("Pradip", 30000000, "Javascript")
param = Employee("Param", 2000000, "Python")
pradip.greet()
pradip.getInfo()