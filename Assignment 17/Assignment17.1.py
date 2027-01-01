#####################################################################################################################
##  
##  Problem Statement : Create an module as Arithmetic which contains 4 functions as Add() for addition, Sub() for 
##                      subtraction, Mult() for multiplication and Div() for division. All functions accepts two 
##                      parameters as number and perform the operation. Write on python program which call all the 
##                      functions from Arithmetic module by accepting the parameters from user.
##
####################################################################################################################

from Arithmetic import Add,Sub,Mult,Div

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Answer = Add(Value1,Value2)
    print("Addition is : ",Answer)

    Answer = Sub(Value1,Value2)
    print("Subtraction is : ",Answer)

    Answer = Mult(Value1,Value2)
    print("Multiplication is : ",Answer)

    Answer = Div(Value1,Value2)
    print("Division is : ",Answer)

if __name__ == "__main__":
    main()