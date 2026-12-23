#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and checks whether it is divisible by 3 and 5.
##  Input : 15
##  Output : 15 is divisible by 3 and 5
##
####################################################################################################################

def ChkDivisible(No):
    Result = ((No % 3 == 0) and ( No % 5 == 0))
    return Result

def main():

    Value = int(input("Enter a number that you want to check :"))
    Ans = ChkDivisible(Value)

    if (Ans == True):
        print(Value,"is divisible by 3 and 5")
    else:
        print(Value,"is not divisible by 3 and 5")

if __name__ == "__main__":
    main()