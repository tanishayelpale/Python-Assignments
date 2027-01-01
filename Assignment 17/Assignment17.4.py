#####################################################################################################################
##  
##  Problem Statement : Write a program which accept one number from user and return addition of its factors.
##  Input : 12
##  Output : 16  (1+2+3+4+6)
##
####################################################################################################################

def Factors(No):
    
    Sum = 0
    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i
    return Sum
        
def main():
    Value = int(input("Enter a number : "))

    Answer = Factors(Value)

    print("Addition of factors is : ",Answer)

if __name__ == "__main__":
    main()