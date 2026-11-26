
print("This is you Excption Handling code")
print("now we have to handle the code")

try:
    num=int(input("Enter the number"))
    result=100/num
    print("Result:",result)
# except ValueError:
#     print("Please enter the valid number")
# except ZeroDivisionError:
#     print("You can not divide by zero")
# else:                      
#     print("Program run successfully")
finally:
    print("This is the mandatory block")