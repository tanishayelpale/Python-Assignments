#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts two numbers and returns minimum number.
##  Input : 10 25           
##  Output : 10
##
####################################################################################################################

def MinNum(No1,No2):
    if(No1 < No2):
        return No1
    else:
        return No2

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Answer = MinNum(Value1,Value2)

    print("Minimum number is : ", Answer)

if __name__ == "__main__":
    main()