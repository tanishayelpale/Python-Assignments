#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints sum of digits.
##  Input : 123
##  Output : 6
##
####################################################################################################################

def SumDigits(No):

    if(No == 0):
        return 1

    X = abs(No)
    Sum = 0

    while(X > 0):
        Digit = X % 10
        Sum = Sum + Digit
        X = X // 10
    return Sum
        
def main():
    Value = int(input("Enter a number : "))

    Answer = SumDigits(Value)
    print(Answer)

if __name__ == "__main__":
    main()