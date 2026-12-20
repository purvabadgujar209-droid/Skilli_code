while True:
    
    print("\n========== CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Check Even or Odd")
    print("6. Check Positive or Negative")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 7:
        print("Thank you for using calculator!")
        break

    elif choice >= 1 and choice <= 4:

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Addition =", a + b)

        elif choice == 2:
            print("Subtraction =", a - b)

        elif choice == 3:
            print("Multiplication =", a * b)

        elif choice == 4:
            if b != 0:
                print("Division =", a / b)
            else:
                print("Cannot divide by zero!")

    elif choice == 5:

        num = int(input("Enter a number: "))

        if num % 2 == 0:
            print("Even number")
        else:
            print("Odd number")

    elif choice == 6:

        num = int(input("Enter a number: "))

        if num > 0:
            print("Positive number")
        elif num < 0:
            print("Negative number")
        else:
            print("Zero")

    else:
        print("Invalid choice! Please try again.")