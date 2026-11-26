age=15
try:
    if age<18:
        raise ValueError("You must be 18")
    print("you are allowed")
except ValueError as e:
    print("Error",e)
else:

    print("access validation")