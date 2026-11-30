class Myclass:
    def __init__(self,marks):
     self.__marks=marks
       
       
       
    @property
    def marks(self):
        return self.__marks
    
    @marks.setter
    def marks(self,marks):
        if marks>0 and marks<100:
            print("valid")
        else:
            print("invalid")
s=Myclass(34)
print("marks",s.marks)
