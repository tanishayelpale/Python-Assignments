#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints square of that number.
##  Input : 5
##  Output : 25
##
####################################################################################################################


def Square(No):
    Result = 0
    Result = No * No
    return Result

def main():
    Value = int(input("Enter the number that you want as Square : "))

    Sqrnum = Square(Value)
    print(Sqrnum)

if __name__ == "__main__":
    main()