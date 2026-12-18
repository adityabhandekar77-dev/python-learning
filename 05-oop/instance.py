class Employee:
    company = "TECHCORP"

    def __init__(self, name):
        self.name = name

e1 = Employee("Alex")
e2 = Employee("Sam")
print(e1.name, e1.company)
print(e2.name, e2.company)

