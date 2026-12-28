#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts three numbers and returns largest number.
##  Input : 10 25 30    
##  Output : 30
##  
####################################################################################################################

# Can't convert into lambda function

def LargeNum(No1,No2,No3):
    if(No1 > No2 and No1 > No3):
        return No1
    elif(No2 > No1 and No2 > No3):
        return No2
    else:
        return No3
    
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Value3 = int(input("Enter third number : "))

    Answer = LargeNum(Value1,Value2,Value3)

    print("Largest number is : ", Answer)

if __name__ == "__main__":
    main()