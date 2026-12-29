#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts two numbers and returns multiplicationn.
##  Input : 10 11     
##  Output : 110
##  
####################################################################################################################

def Multiplication(No1,No2):
    return(No1 * No2)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Answer = Multiplication(Value1,Value2)

    print("Multiplication is : ", Answer)

if __name__ == "__main__":
    main()