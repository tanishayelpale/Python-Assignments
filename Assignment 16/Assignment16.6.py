#####################################################################################################################
##  
##  Problem Statement : Write a program which accept number from user and check whether that number is positive or 
##                      negative or zero.                
##  Input : 11       Output : Positive
##  Input : -8       Output : Negative
##  Input :  0       Output : Zero
##################################################################################################################

def ChkNum(No):
    if(No > 0):
        return "Positive"
    elif(No < 0):
        return "Negative"
    else:
        return "Zero"

def main():
    Value = int(input("Enter a number : "))

    Result = ChkNum(Value)

    print(Result)


if __name__ == "__main__":
    main()