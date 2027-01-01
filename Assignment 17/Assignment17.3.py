#####################################################################################################################
##  
##  Problem Statement : Write a program which accept one number from user and return its factorial.
##  Input : 5
##  Output : 120
##
####################################################################################################################

def Factorial(No):
    if(No < 0):
        return None

    Fnum = 1
    for i in range(1,No + 1):
        Fnum = Fnum * i

    return Fnum

def main():
    Value = int(input("Enter a number : "))

    Answer = Factorial(Value)

    print("Factorial is : ",Answer)


if __name__ == "__main__":
    main()