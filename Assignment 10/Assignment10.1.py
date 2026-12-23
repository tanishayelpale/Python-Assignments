#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints multiplication of that number.
##  Input : 4
##  Output : 4  8  12  16  20  24  28  32  36  40
##
####################################################################################################################

def Multable(No):
    Data =  []
    for i in range(1,11):
        Result = No * i
        Data.append(Result)
    return Data
    
def main():

    Value = int(input("Enter a number you want as multiplication table : "))

    Ans = Multable(Value)

    print(Ans)

if __name__ == "__main__":
    main()
