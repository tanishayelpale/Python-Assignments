#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and returns its square.
##  Input : 5          
##  Output : 25
##
####################################################################################################################

def Square(No):
    return (No ** 2)

def main():
    Value = int(input("Enter a number : "))

    Answer = Square(Value)

    print("Square is : ",Answer)
    
if __name__ == "__main__":
    main()
