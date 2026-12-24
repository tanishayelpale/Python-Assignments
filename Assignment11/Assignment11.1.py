#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and checks whether it is prime or nt.
##  Input : 11
##  Output : Prime Number
##
####################################################################################################################

def ChkPrime(No):
    if(No <= 1):
        return False

    for i in range(2,No):
        if(No % i == 0):
           return False

    return True

def main():
    Value = int(input("Enter a number you want to check : "))

    Result = ChkPrime(Value)

    if(Result == True):
        print("Prime Number")
    else:
        print("Not a Prime Number")


if __name__ == "__main__":
    main()
