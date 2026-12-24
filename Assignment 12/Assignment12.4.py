#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and prints that many numbers starting from 1.
##  Input : 5
##  Output : 1  2   3   4   5
##
####################################################################################################################

def ListNumbers(No):
    Data = []

    for i in range(1,No + 1):
        Data.append(i)
    return Data
            
def main():

    Value = int(input("Enter a number : "))

    Answer = ListNumbers(Value)

    print(Answer)

if __name__ == "__main__":
    main()