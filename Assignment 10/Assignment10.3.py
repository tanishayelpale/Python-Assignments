#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints factorial of that number.
##  Input : 5
##  Output : 120
##
####################################################################################################################

def Factorial(No):

    if(No < 0):
        return None

    Fnum = 1
    for i in range(1, No + 1):
        Fnum = Fnum * i
    return Fnum

def main():
    Value = int(input("Enter a number you want in factorial : "))

    Answer = Factorial(Value)

    print(Answer)

if __name__ == "__main__":
    main()