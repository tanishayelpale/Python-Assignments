####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and returns its cube.
##  Input : 5          
##  Output : 125
##
####################################################################################################################

def Cube(No):
    return (No ** 3)

def main():
    Value = int(input("Enter a number : "))

    Answer = Cube(Value)

    print("Cube is : ",Answer)

if __name__ == "__main__":
    main()