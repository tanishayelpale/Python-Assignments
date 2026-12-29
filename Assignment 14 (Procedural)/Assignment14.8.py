#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts two numbers and returns addition.
##  Input : 10 11     
##  Output : 21
##  
####################################################################################################################

def Addition(No1,No2):
    return (No1 + No2)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Answer = Addition(Value1,Value2)

    print("Addition is : ",Answer)

if __name__ == "__main__":
    main()