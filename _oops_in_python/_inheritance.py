class Employee:
    company = "ITC"
    name = "Default name"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.company}")
    
class Coder:
         language = "Python"
         def printLanguage(self):
             print(f"The programming language use {self.language}")

class Programmer(Employee, Coder):
         company = "ITC Infotech"   
         def showLanguage(self):
               print(f"The name {self.company} and he is good with {self.language} language")     
        


a = Employee()
b = Programmer()

a.name = "Pradip"
a.salary= 50000
a.show()

b.name = "Param"
b.salary = 50000
b.show()
b.language = "Javascript"
# b.showLanguage()
b.printLanguage()


