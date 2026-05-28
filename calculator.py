def calculator():
    
    num1=float(input("Enter 1st no.: "))
    num2=float(input("Enter 2nd no.: "))
    operation=input('''
    Please type math operation:
    + for Addition
    - for Subtraction
    * for Multiplication
    / for Division
    ''')
    if operation=='+':
        print(num1+num2)
    elif operation=='-':
        print(num1-num2)
    elif operation=='*':
        print(num1*num2)
    elif operation=='/':
        print(num1/num2)
    else:
        print("Enter valid input")
calculator()