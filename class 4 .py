import grade
import threading
import time
from datetime import datetime

#Custom Exception
class InvalidError(Exception):
    pass


class Student:
    def __init__(self,name,roll,marks,admission_time):
        self.name=name
        self.roll=roll
        self.__marks=marks
        self.admission_time=datetime.strptime(admission_time,"%d-%m-%y")
        
    def set_marks(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.__marks=marks
       
        
    def get_marks(self):
        return self.__marks

    def display(self):
        print("Name",self.name)
        print("Roll",self.roll)
        print("admission",self.admission_time)
    def calculate_grade(self):
        return grade.calculate_grade(self.get_marks())
    
class MeritStudent(Student):
   
    def calculate_grade(self):
        marks=self.get_marks()
        if marks==100:
            return "Outstanding"
        else:
            return super().calculate_grade()
        
marks=int(input("enter the marks"))
      
try:
    if marks <0 or marks>100:
        raise InvalidError("Marks must not bei n")
    else:
        
        print("valid")
except InvalidError as e :
    print("error",e)     
else:
    print("heuuuu")
     



def generate_report():
    print("Report generation started")

    time.sleep(3)

    print("Report generated successfully")




print("Main program completed")    
    
class Department():
    def __init__(self):
        self.students=[]
    def addstudent(self,student):
        self.students.append(student)  
    def show_student(self):
        for s in self.students:
            print(s.name,s.roll,s.get_marks())
            
            
s=Student("Purva",1,76,"26-2-20")
s = MeritStudent("Purva", 1,marks, "26-2-20")
s.display()
print("Marks",s.get_marks())
print("Grade",s.calculate_grade())

d=Department()
d.addstudent(Student("amit",1,56,"4-7-23"))

d.show_student()
t1 = threading.Thread(target=generate_report)

t1.start()
t1.join()