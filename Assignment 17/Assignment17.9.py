#####################################################################################################################
##  
##  Problem Statement : Write a program which accept number from user and number of digits in that number.
##  Input : 5187934
##  Output : 7
##
####################################################################################################################

def CntDigits(No):
    if(No == 0):
        return 1

    x = abs(No)
    Count = 0
    while(x > 0):
        x = x // 10
        Count = Count + 1
    return Count

def main():
    Value = int(input("Enter a number : "))

    Answer = CntDigits(Value)

    print("Count of digits is : ",Answer)

if __name__ == "__main__":
    main()