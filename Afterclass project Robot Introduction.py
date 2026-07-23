class Student:
    def __init__(self, name,):
        self.name = name

    def details(self):
        print(f"My name is {self.name}.")

s1 = Student("Tom")
s2 = Student("Jerry")

s1.details()
s2.details()