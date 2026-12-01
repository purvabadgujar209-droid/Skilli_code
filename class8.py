class Employee:
    def __init__(self, salary):
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            print("Invalid salary!")


e1 = Employee(25000)

print("Salary:", e1.salary)
e1.salary=40000
print("Updated Salary:", e1.salary)