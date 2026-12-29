#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns maximum
##                      element.
##  Input : 2 4 7 6
##  Output : 7
##  
####################################################################################################################

def MaxNum(Curr_No,Next_No):
    if(Curr_No > Next_No):
        return Curr_No
    else:
        return Next_No

def reduceX(Task,Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no)

    return Ret

def main():
    Data = []

    Size = int(input("Enter total elements : "))

    print("Enter elements : ")

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    RData = reduceX(MaxNum,Data)

    print("Data after reduce : ",RData)


if __name__ == "__main__":
    main()