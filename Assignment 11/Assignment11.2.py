#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints count of digits in that number.
##  Input : 7521
##  Output : 4
##
####################################################################################################################

def CntDigits(No):

    if No == 0:
        return 1

    x = abs(No)
    count = 0
    while(x > 0):
        x = x // 10
        count = count + 1
    return count

def main():
    Value = int(input("Enter a number : "))

    Answer = CntDigits(Value)
    print(Answer)


if __name__ == "__main__":
    main()