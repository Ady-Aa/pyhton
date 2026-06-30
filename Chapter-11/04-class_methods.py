# class Employee:
#     a= 1
#     @classmethod   #class Decorator
#     def show(cls):
#         print(f" The value of a is {cls.a}")

# e = Employee()

# e.a = 45

# e.show()



#Property decorator

class Employee:
    a= 1
    @classmethod   #class Decorator
    def show(cls):
        print(f" The value of a is {cls.a}")
    
    @property
    def name(self):
        return self.ename

e = Employee()

print(e.name)