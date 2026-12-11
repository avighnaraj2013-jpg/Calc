
def add(a,b):
    return(a+b)
def subtract(a,b):
    return(a-b)
def multiply(a,b):
    return(a*b)
def divide(a,b):
    return(a/b)
print("Calculator")
print("Please enter 2 numbers for it to add,subtract,multiply and divide")
try:
    a=int(input("Enter the first number:"))
    b=int(input("Enter the second number:"))
    choice=input("Enter your choice to calculate: ")
    if choice=="+":
        print("Sum is: ",add(a,b))
    elif choice=="-":
            print("The subtraction is: ",subtract(a,b))
    elif choice=="*":
            print("multiplication is: ",multiply(a,b))
    elif choice=="/":
            print("The division is: ",divide(a,b))    
except ValueError:
    print("Please enter the right number")
except ZeroDivisionError:
     print("Cannot divide by zero")



        
    