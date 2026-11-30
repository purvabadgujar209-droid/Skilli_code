
import math as m

class myclass:
    def __init__(self,python,adbms,sql):
       self.__python=python
       self.__adbms=adbms
       self.__sql=sql
       
    def set_sub(self,python,adbms,sql):
        
        self.__python=python
        self.__adbms=adbms
        self.__sql=sql
    def get_sub(self):
        total=self.__python+self.__adbms+self.__sql
        m.per=total/3
        
     
        print("Python :", self.__python) 
        print("DSA :", self.__sql)
        print("ADBMS :", self.__adbms)
        print("Total :", total) 
        print("Percentage :", m.per)
        
python = float(input("Enter Python Marks  ")) 
adbms= float(input("Enetr DSA Marks "))
sql= float(input("Enter ADBMS Marks "))
s=myclass(python,adbms,sql)

s.get_sub()
