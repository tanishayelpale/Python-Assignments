#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts one number and checks whether it is perfect or not.
##  Input : 6       
##  Output : Perfect Number
##
####################################################################################################################def ChkPerfect(No):

def ChkPerfect(No):
    Sum = 0
    if(No <= 0):
        return False

    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i

    if Sum == No:
        return True
    else:
        return False

def main():
    Value = int(input("Enter a number to check whether it is perfect or not : "))

    Answer = ChkPerfect(Value)

    if(Answer == True):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()