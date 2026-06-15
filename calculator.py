print("CALCULATOR")
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
operation=input("Enter tghe operation you want to perform (+,-,*,/):")
if operation=="+":
    result=num1+num2
    print(f"The result of {num1} + {num2} is : {result}")
elif operation=="-":
    result=num1-num2
    print(f"The result of {num1} - {num2} is :  {result}")
elif operation=="*":
    result=num1*num2
    print(f"The result of {num1} * {num2} is : {result}")
elif operation=="/":
    result=num1/num2
    print(f"The result of {num1} / {num2} is : {result}")
else:
    print("Invalid operation")
