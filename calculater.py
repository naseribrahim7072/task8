def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2
while True:
    operation=input("Enter operation (+,-,*,/) or q to quit: ")
    if operation=="q":
        break
    n1=float(input("Enter first number: "))
    n2=float(input("Enter second number: "))
    if operation=="+":
        print(add(n1,n2))
    elif operation=="-":
        print(subtract(n1,n2))
    elif operation=="*":
        print(multiply(n1,n2))
    elif operation=="/":
        print(divide(n1,n2))