#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and returns True if number is odd otherwise
##                      False.
##  Input : 15         
##  Output : True
##
##  Input : 10         
##  Output : False
##  
####################################################################################################################

ChkOddNum = lambda No : True if(No % 2 != 0) else False

def main():
    Value = int(input("Enter a number to check odd or not : "))

    Answer = ChkOddNum(Value)

    print(Answer)

if __name__ == "__main__":
    main()