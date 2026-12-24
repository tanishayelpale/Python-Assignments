#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints all even numbers till that number.
##  Input : 10
##  Output : 2  4   6   8   10
##
####################################################################################################################

def EvenNum(No):
    Data = []

    for i in range(1,No+1):
        if i % 2 == 0:
            Data.append(i)
    return Data

def main():

    Value = int(input("Enter a number till you want even : "))

    Answer = EvenNum(Value)

    print(Answer)

if __name__ == "__main__":
    main()
