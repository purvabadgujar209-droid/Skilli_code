try:
    num=int(input("Enter the number"))
    result=100/num
    print("Result:",result)
except ValueError:
    print("Please enter the valid number")
except ZeroDivisionError:
    print("You can not divide by zero")