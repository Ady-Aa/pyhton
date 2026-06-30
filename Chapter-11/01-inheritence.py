class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and salary is {self.salary}")


# class Programmer:
#     company = "Infocys"
#     def show(self):
#         print(f"The name is {self.name} and salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The Name is {self.name} and He is good at {self.language} language")


class Programmer(Employee):
    company = "aapke"
    def showLanguage(self):
        print(f"The Name is {self.name} and He is good at {self.language} language")

a= Employee()
b = Programmer()

print(a.company, b.company)