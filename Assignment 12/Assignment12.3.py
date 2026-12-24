#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts two numbers and prints addition,subtraction,multiplication and
##                      division.
##  Input : 4
##          2
##          
##  Output : Addition is : 6
##           Subtraction is : 2
##           Multiplication is : 8  
##           Division is : 2
####################################################################################################################

def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Subtraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1,No2):
    Result = 0
    Result = No1 / No2
    return Result


def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Answer = Addition(Value1,Value2)
    print("Addition is : ",Answer)

    Answer = Subtraction(Value1,Value2)
    print("Subtraction is : ",Answer)

    Answer = Multiplication(Value1,Value2)
    print("Multiplication is : ",Answer)

    Answer = Division(Value1,Value2)
    print("Division is : ",Answer)

if __name__ == "__main__":
    main()