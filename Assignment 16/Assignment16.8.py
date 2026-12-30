#####################################################################################################################
##  
##  Problem Statement : Write a program which accept name from user and print that number of "*" on screen.
##  
##  Input : 5        
##  Output : *  *  *  *  *      
##
##################################################################################################################

def Pattern(No):
    Result = []

    for i in range(No):
        Result.append("*")
    return Result
    
def main():
    Size = int(input("Enter size : "))

    Ans = Pattern(Size)
    for no in Ans:
        print("*",end = " ")

if __name__ == "__main__":
    main()