#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and prints its factors.
##  Input : 12
##  Output : 1  2   3   4   6   12
##
####################################################################################################################

def Factors(No):
    Factors_List = []

    for i in range(1,No + 1):
        if(No % i == 0):
            Factors_List.append(i)
    return Factors_List

def main():
    Value = int(input("Enter a number that you wants its factors : "))

    Answer = Factors(Value)

    print(Answer)

if __name__ == "__main__":
    main()