
import threading
import time
from datetime import date


# Custom Exception
class InvalidMarksError(Exception):
    pass


# Q1: Class and Constructor
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.set_marks(marks)
        self.admission_date = date.today()

    # Q3: Getter
    def get_marks(self):
        return self.__marks

    # Q3: Setter
    def set_marks(self, marks):
        if not 0 <= marks <= 100:
            raise InvalidMarksError("Marks must be between 0 and 100")
        self.__marks = marks

    # Q4: Business Logic
    def calculate_grade(self):
        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 75:
            return "B"
        elif self.__marks >= 50:
            return "C"
        else:
            return "Fail"

    # Q2: Display Method
    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Grade:", self.calculate_grade())
        print("Admission Date:", self.admission_date)

    # Q9: Operator Overloading
    def __add__(self, other):
        return self.__marks + other.__marks


# Q8: Inheritance and Method Overriding
class MeritStudent(Student):
    def calculate_grade(self):
        if self.get_marks() >= 80:
            return "Merit"
        return "Regular"
   

# Q5: Container Class / Composition
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for s in self.students:
            s.display()
            print("----------------")

    # Q10: Multithreading
    def generate_report(self):
        print("Generating Department Report...")
        time.sleep(2)
        print("Report Generated Successfully!")


# Main Program
try:
    s1 = Student(1, "Amit", 85)
    s2 = MeritStudent(2, "Neha", 95)

    # Q2: Object Creation
    print("STUDENT DETAILS")
    s1.display()

    print("\nMERIT STUDENT")
    s2.display()

    # Q3: Setter
    s1.set_marks(90)
    print("\nUpdated Marks:", s1.get_marks())

    # Q5: Department
    d = Department("Computer Science")
    d.add_student(s1)
    d.add_student(s2)

    print("\nDEPARTMENT STUDENTS")
    d.display_students()

    # Q9: Operator Overloading
    print("Total Marks:", s1 + s2)

    # Q6: Exception Handling
    s1.set_marks(150)

except InvalidMarksError as e:
    print("Error:", e)

# Q10: Thread Creation
t = threading.Thread(target=d.generate_report)
t.start()
t.join()

print("Main Program Completed")
