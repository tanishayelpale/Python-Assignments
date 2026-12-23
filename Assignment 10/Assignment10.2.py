#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints sum of N natural numbers.
##  Input : 5
##  Output : 15
##
####################################################################################################################

def SumNatural(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i
    return Sum

def main():
    Value = int(input("Enter number of elements : "))

    Answer = SumNatural(Value)

    print(Answer)

if __name__ == "__main__":
    main()