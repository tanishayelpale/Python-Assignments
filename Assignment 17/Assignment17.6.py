#####################################################################################################################
##  
##  Problem Statement : Write a program which accept one number and display below pattern.
##  Input : 5
##  Output : * * * * *
##           * * * * 
##           * * * 
##           * * 
##           * 
##
####################################################################################################################

def Pattern(Star):
    for i in range(Star,0,-1):
        for j in range(i):
            print("*",end =" ")
        print()

def main():
    Value = int(input("Enter a number : "))

    Pattern(Value)


if __name__ == "__main__":
    main()