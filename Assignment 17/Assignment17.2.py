#####################################################################################################################
##  
##  Problem Statement : Write a program which accept one number and display below pattern.
##  Input : 5
##  Output : * * * * *
##           * * * * *
##           * * * * *
##           * * * * *
##           * * * * *
##
####################################################################################################################

def Pattern(Star):
    for i in range(1,Star + 1):
        for j in range(1,Star + 1):
            print("*",end = " ")
        print()

def main():
    Value = int(input("Enter a number : "))

    Pattern(Value)

if __name__ == "__main__":
    main()