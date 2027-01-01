#####################################################################################################################
##  
##  Problem Statement : Write a program which accept number from user and sum of digits in that number.
##  Input : 5187934
##  Output : 37
##
####################################################################################################################

def SumDigits(No):
    if(No == 0):
        return 1

    x = abs(No)
    Sum = 0

    while(x > 0):
        Digit = x % 10
        Sum = Sum + Digit
        x = x // 10
    return Sum

def main():
    Value = int(input("Enter a number : "))

    Answer = SumDigits(Value)

    print("Sum of digits is : ",Answer)

if __name__ == "__main__":
    main()