#Calculator
print("WelCome To Calulator App..!")


ch = 'Yes'

while ch.lower() !="no":
    try:
        a = int(input("Enter First Number: "))
        b = int(input("Enter second number: "))
        print("\n Choose an operation: ")
        print("1 Addition (+)")
        print("2 Subtraction (-)")
        print("3 Multiplication (*)")
        print("4 Division (/)")



        Operation = input("Enter your choice(1/2/3/4 or +,-,*,/): ")


        if Operation == '1'or Operation == '+':
            print(f"{a} + {b} = {a + b}")
        elif Operation == '2'or Operation == '-':
            print(f"{a} - {b} = {a - b}")
        elif Operation == '3'or Operation == '*':
            print(f"{a} * {b} = {a * b}")
        elif Operation == '4'or Operation == '/':
            if b != 0:
                print(f"{a} / {b} = {a / b}")
            else:
                print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Invalid input. Place enter numeric values.")

    ch = input("\nDo you want to cantinue? (Yes/No): ")
    print()

print("Thank you for using the Calculate App!")




        


