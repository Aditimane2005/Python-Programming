while True:
    print("\n ===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter Your Choice:"))
    if choice ==5:
        print("Thank You!")
        break
    if choice >= 1 and choice <=4:
        a = float(input ("Enter First num:"))
        b = float(input ("Enter second num:"))
        if choice == 1:
            print("Result:" , a + b)
        elif choice ==2:
            print("Result:" , a - b)
        elif choice == 3:
            print("Result:" , a * b)
        elif choice == 4:
            if b != 0:
                print("Result:" , a / b)
            else:
                print("Cannot divide by zero")
        else:
            print("Invalid Choice")
                