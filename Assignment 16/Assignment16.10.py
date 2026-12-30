#####################################################################################################################
##  
##  Problem Statement : Write a program which accept name from user and display length of its name.
##  
##  Input : Marvellous
##  Output : 10 
##
##################################################################################################################

def StrLength(SVal):
    return len(SVal)

def main():

    Value = str(input("Enter a string : "))

    Result = StrLength(Value)

    print("Length of String : ",Result)

if __name__ == "__main__":
    main()