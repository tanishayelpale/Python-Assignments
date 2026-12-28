#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns maximum
##                      element.
##  Input : 2 4 7 6
##  Output : 7
##  
####################################################################################################################

MaxNum = lambda Curr_Num,Next_Num : Curr_Num if(Curr_Num > Next_Num) else Next_Num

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