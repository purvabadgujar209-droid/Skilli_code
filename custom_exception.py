
class MyAgeError(Exception):
    pass
try:
    age=15
    if age<18:
        raise MyAgeError("You must be 18")
   
# except MyAgeError as e:
#     print("Error",e)
finally:

    print("access validation")