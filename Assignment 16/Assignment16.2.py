#####################################################################################################################
##  
##  Problem Statement : Write a program which contains one function named as ChkNum() which accept one parameter as 
##                      number. If number is even then it should display "Even Number" otherwise display "Odd Number"
##                      on console.
##  Input : 11   
##  Output : Odd Number
##  
##  Input : 8   
##  Output : Even Number
####################################################################################################################

def ChkNum(No):
    if(No % 2 == 0):
        return True
    else:
        return False

def main():

    Value = int(input("Enter a number : "))

    Result = ChkNum(Value)

    if(Result == True):
        print("Even Number")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()