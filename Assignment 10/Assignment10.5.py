#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints all odd numbers till that number.
##  Input : 10
##  Output : 1  3   5   7   9
##
####################################################################################################################

def OddNum(No):
    Data = []

    for i in range(1,No+1):
        if(i % 2 != 0):
            Data.append(i)
    return Data

def main():
    Value = int(input("Enter number till you want odd : "))

    Answer = OddNum(Value)
    print(Answer)

if __name__ == "__main__":
    main()
