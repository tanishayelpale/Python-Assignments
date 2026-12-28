#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and returns True if number is even otherwise
##                      False.
##  Input : 10         
##  Output : True
##  
##  Input : 15         
##  Output : False
##
####################################################################################################################

ChkEvenNum = lambda No : True if (No % 2 == 0) else False

def main():
    Value = int(input("Enter a number to check even or not : "))

    Answer = ChkEvenNum(Value)

    print(Answer)

if __name__ == "__main__":
    main()