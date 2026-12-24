#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints reverse of that number.
##  Input : 123
##  Output : 321
##
####################################################################################################################

def RevNum(No):
    Rnum = 0

    while(No > 0):
        Ldigit = No % 10
        Rnum = (Rnum * 10) + Ldigit
        No = No // 10

    return Rnum

def main():
    Value = int(input("Enter a number that you want reverse : "))

    Answer = RevNum(Value)

    print(Answer)

if __name__ == "__main__":
    main()