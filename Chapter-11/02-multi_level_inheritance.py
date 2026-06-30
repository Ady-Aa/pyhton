class Employee:
    company = "ITC"
    salary = 150000
    def show(self):
        print(f"The name is {self.company} and salary is {self.salary}")


class Coder:
    language= "Python"
    def printLang(self):
        print(f"Out of all language here is your language {self.language}")



class Programmer(Employee, Coder):
    company = "Infocys"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.language} language")


a = Employee()
b = Programmer()

b.show()
print(b.company)
b.printLang()
b.showLanguage()