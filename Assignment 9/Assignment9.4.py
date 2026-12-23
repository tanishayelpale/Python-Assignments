#####################################################################################################################
##  
##  Problem Statement : Write a program which one number and prints cube of that number.
##  Input : 5
##  Output : 125
##
####################################################################################################################


def Cube(No):
    Result = 0
    Result = No * No * No
    return Result

def main():
    Value = int(input("Enter a number you want as cube : "))

    Cunum = Cube(Value)
    print(Cunum)

if __name__ == "__main__":
    main()