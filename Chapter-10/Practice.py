# 1 Question
'''

class Programmer:
    company= "Microsoft"
    

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin


p = Programmer("Aaditya", 600000, 200145)
r = Programmer("Rohan", 180000, 2002351)


print(p.name, p.salary, p.pin)
print(r.name, r.salary, r.pin)


'''


#2 Question

'''

class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f" The square of {self.n} is {self.n*self.n}")
    def cube(self):
        print(f" The cube of {self.n} is {self.n*self.n*self.n}")
    def squareRoot(self):
        print(f" The cube of {self.n} is {self.n**1/2}")

n = Calculator(13)

n.square()
n.cube()
n.squareRoot()

'''

# Qusetion 3

class Train:
    def book(self):
        print("Ticket os booked in train ")

    def getStatus(self, trainNo):
        pass

    def getFare(self, trainNo, fro, to):
        pass