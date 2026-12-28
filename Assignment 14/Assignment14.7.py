#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and returns True if divisible by 5. 
##  Input : 15         
##  Output : True
##
##  Input : 18         
##  Output : False
##  
####################################################################################################################

ChkDivisible = lambda No : True if (No % 5 == 0) else False

def main():
    Value = int(input("Enter a number to check divisible by 5 or not : "))

    Answer = ChkDivisible(Value)

    print(Answer)

if __name__ == "__main__":
    main()