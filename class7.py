import time
from datetime import datetime
import salary
import threading

class InvalidSalaryError (Exception):
    pass

class Employee:
    def __init__(self,ID, name ,salary,basic,joining):
        self.ID=ID
        self.name=name
        self.__salary=salary
        self.basic=basic 
        self.joining=datetime.strptime(joining,"%d-%m-%y")
    def display_details(self):
        print("Name",self.name)
        print("ID",self.ID)
        hra = self.calculate_hra()
        da = self.calculate_da()
        
        total = self.basic + hra + da
        print("Basic Salary:", self.basic)
        print("HRA:", hra)
        print("DA:", da)
        print("Total Salary:", total)
        print("Joining",self.joining)
        
      
    def set_salary(self,salary):
        self.__salary=salary
    def get_salary(self):
        return self.__salary

    
    def calculate_hra(self):
        return self.basic *20/100
        
    
    def calculate_da(self):
        return self.basic * 10 / 100
    def salary_calculate(self):
        return salary.calculate_salary(self.get_salary())
    
    
    
    
    
salary=int(input("salary"))
try:
    
    if salary<0:
        raise InvalidSalaryError("Invalid")
    else:
        print("Valid")
except InvalidSalaryError as e:
    print("Error",e)
else:
    print("normal")
class Manager(Employee):
    def salary_calculate(self):
        if salary>6000:
            print("Added Bonus")
        else:
            return super().calculate_salary()
            
    
      
  
class Department:
    def __init__(self):
    
        self.employee=[]
    def add_employee(self,employees):
        self.employee.append(employees)
    def display_employee(self):
        for e in self.employee:
            print(e.name,e.ID,e.get_salary(),e.basic)
# class EmployeePerformance:
#     per1=int(input("accept score1"))
#     per2=int(input("accept score2"))          


def generate_report():
    print("a")
    time.sleep(2)
    print("b")
t1=threading.Thread(target=generate_report)
t2=threading.Thread(target=generate_report)

t1.start()
t2.start()
t1.join()
t2.join()

e=Employee(1,"Amit",45000,2000,"6-8-65")
e1=Employee(2,"Anjut",54050,2000,"8-6-34")
e2=Employee(3,"Priti",56500,2000,"3-4-23")
e=Manager(4,"Ammmit",45000,2000,"6-8-65")
print("salary",e.salary_calculate())
e.display_details()
e1.display_details()
e2.display_details()
print("salary",e.get_salary())
print("HRa",e1.calculate_hra())
print("Da",e1.calculate_da())
d=Department()
d.add_employee(Employee("a",1,56778,2000,"5-4-76"))
d.display_employee()

