#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and prints its binary equivalent.
##  Input : 5    
##  Output : 101
##
####################################################################################################################

def BinaryNum(No):
    Bnum = 0
    Digit = 1

    while(No > 0):
        Bnum = Bnum + (No % 2) * Digit
        Digit = Digit * 10
        No = No // 2

    return Bnum

def main():
    Value = int(input("Enter a number : "))

    Answer = BinaryNum(Value)

    print(Answer)

if __name__ == "__main__":
    main()