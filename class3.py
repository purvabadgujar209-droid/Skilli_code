

class Student:
    
    count=0
    def __init__(self,name,roll):
        
        self.name=name
        self.roll=roll
        Student.count+=1
        print("created")
    def __del__(self):
        Student.count-=1
        print("delted")
    @classmethod
    def total(cls):
        print("total",Student.count)
        
s=Student("A",1)
s1=Student("B",2)
s2=Student("C",3)

Student.total()
del s1
Student.total()

    
        