print("My calculator")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Menu")
print("1.Add")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")

choice = input("Enter the option: ")

if choice == "1":
    print("Add the number",num1+num2)

elif choice == "2":
    print("Substraction",num1-num2)

elif choice == "3":
    print("Multiplication",num1*num2)

elif choice == "4":
    if num2 != 0 :
        print("result",num1/num2)
    else:
        print("Error:Cannot be divided by zero")

else:
    print("Invalid choice")