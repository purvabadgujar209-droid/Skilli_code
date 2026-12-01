class Employee:
    def __init__(self,ID, name ,salary,basic=2000):
        self.ID=ID
        self.name=name
        self.__salary=salary
        self.basic=basic 
    def display_details(self):
        print("Name",self.name)
        print("ID",self.ID)
      
    def set_salary(self,salary):
        self.__salary=salary
    def get_salary(self):
        return self.__salary

    
    def calculate_hdr(self):
        return self.basic *20/100
        
e=Employee(1,"Amit",5000)
e1=Employee(2,"Anjut",5050)
e2=Employee(3,"Priti",5600)
e.display_details()
e1.display_details()
e2.display_details()
print("salary",e.get_salary())