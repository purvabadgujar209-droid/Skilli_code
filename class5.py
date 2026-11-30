import grade
import threading
import time
from datetime import datetime 
class InvalidError(Exception):
    pass
class Student:
    def __init__(self,name,roll,marks,admission_date):
        self.name=name
        self.roll=roll
        self.__marks=marks
        self.admission_date=datetime.strptime(admission_date,"%d-%m-%y")
        
        
    def display(self):
        print("Name",self.name)
        print("Roll",self.roll)
        print("Admisison",self.admission_date)
    def set_marks(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def calculate_grade(self):
        return grade.calculate_grade(self.get_marks())
class MeritStudent(Student):
    def calculate_grade(self):
        marks=self.get_marks()
        if marks==100:
            return "Outstanding"
        else:
            return super().calculate_grade()
def report():
    print("start")
    time.sleep(4)
    print("end")
t=threading.Thread(target=report)
t.start()
t.join()      
        
class Department:
    def __init__(self):
        self.students=[]
    def add_students(self,student):
        self.students.append(student)
    def shoW_student(self):
        for s in self.students:
            print(s.name,s.roll,s.get_marks())
marks=int(input("enter marks"))
try:
    if marks<0 or marks>100:
        raise InvalidError ("Not correct")
except InvalidError as e:
    print("Error ",e)
else:
    print("nothing went wrong")
    

s=Student("Purva",1,66,"26-8-56")
s.display()
s=MeritStudent("Om",3,marks,"4-5-67")
print("Grade",s.calculate_grade())
print("marks",s.get_marks())
d=Department()
d.add_students(Student("Amit",1,87,"23-8-67"))
d.add_students(Student("Om",2,22,"5-5-45"))
d.shoW_student()

