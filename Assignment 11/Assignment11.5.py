#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and checks whether it is palindrome or not.
##  Input : 121
##  Output : Palindrome
##
####################################################################################################################

def ChkPalindrome(No):
    ONum = No
    RNum = 0

    while(No > 0):
        Ldigit = No % 10
        RNum = (RNum * 10) + Ldigit
        No = No // 10

    Result = (ONum == RNum)

    return Result

def main():
    Value = int(input("Enter a number to check whether is it palindrome : "))

    Answer = ChkPalindrome(Value)

    if(Answer == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()