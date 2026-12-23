#####################################################################################################################
##  
##  Problem Statement : Write a program which contains one function ChkGreater() that accepts two numbers and prints
##                      greater number.
##  Input : 10 20
##  Output : 20 is greater
##
####################################################################################################################

def ChkGreater(No1,No2):
    if(No1 > No2):
        return No1
    else:
        return No2

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Grtnum = ChkGreater(Value1, Value2)
    print(Grtnum,"is greater")

if __name__ == "__main__":
    main()