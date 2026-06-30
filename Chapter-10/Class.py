class Student:
    section = "gold"   #this is class attribute
    fees = 150000
    program = "B_tech"

    def __init__(self, name, fees, program):  #thiis is dunder method python which automaticaly called  (it is defined wiht __ __)
        print("i am creating an object ")
        self.name = name
        self.program = program
        self.fees = fees


    def getInfo(self):
        print(f"The fee of {self.program} of {self.section} is {self.fees}")

    @staticmethod
    def greet ():
        print("Hello, Student Good Morning ")

    

aaditya = Student("aaditya", 180000, "B_com")
# aaditya.name = "Aaditya"
print(aaditya.section, aaditya.fees, "and", aaditya.program  )
# aaditya.greet()
# aaditya.getInfo()

# print(aaditya.name)