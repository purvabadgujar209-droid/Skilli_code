
import grade
import datetime
import threading
import time

class InvalidmarksException(Exception):
    pass

class Student:
    def __init__(self,roll,name,marks,admission_date):
       self.roll=roll
       self.name=name
       self.__marks=0
       self.set_marks(marks)
       
       self.admission_date=datetime.datetime.strptime(admission_date,"%d-%m-%y").date()
       
    def calculate_grade(self):
        return grade.calculate_grade(self.__marks)
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
        if marks <0 or marks >100:
            raise InvalidmarksException("marks must be between 0 and 100")
        
        self.__marks=marks
   
    def display(self):
        print("Roll NO",self.roll)  
        print("Name",self.name) 
        print("Marks",self.__marks)
        print("Grade",grade.calculate_grade(self.__marks))
        print("admission",self.admission_date)
        
class MeritStudent(Student):
    def calculate_grade(self):
            if self.get_marks()>=95:
                return "Outstanding"
            else:
                return super().calculate_grade()    
            
def report():
    print("Before Report")
    time.sleep(3)
    print("After Report")

t1 = threading.Thread(target=report)
t1.start()
t1.join()

print("Completed")
    
     
class Department:
    def __init__(self,dept_name)  :
        self.dept_name=dept_name
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
    def display_student(self):
        print("Depratmnt",self.dept_name)
        for s1 in self.students:
            s1.display()           
        
           
       


    
    

s1=Student(1,"Amit",60,"27-11-20")

m1=MeritStudent(2,"Om",90,"12-12-24")

        
try:
    s1.set_marks(150)
except InvalidmarksException as e:
    print("Error",e)

d1=Department("computer")
d1.add_student(s1)
d1.add_student(m1)

s1.display()

        