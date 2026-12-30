#####################################################################################################################
##  
##  Problem Statement : Write a program which contains one function which accept number from user and returns true if
##                      number is divisible by 5 otherwise return false.                
##  Input : 8       Output : False
##  Input : 25      Output : True
##
##################################################################################################################

def ChkDivisible(No):
    return (No % 5 == 0)

def main():
    Value = int(input("Enter a number to check divisible by 5 or not : "))

    Result = ChkDivisible(Value)

    print(Result)

if __name__ == "__main__":
    main()