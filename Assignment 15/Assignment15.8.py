#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using filter() which accepts list of numbers and returns list of 
##                      numbers which is divisible by 3 and 5.
##  Input : 9 15 25 30
##  Output : 9 30
##  
####################################################################################################################

ChkDivisible = lambda No : ((No % 3 == 0) and (No % 5 == 0))

def filterX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result

def main():
    Data = []
    Size = int(input("Enter total elements : "))

    print("Enter elements : ")
    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    FData = list(filterX(ChkDivisible,Data))

    print("Data after reduce : ",FData)

if __name__ == "__main__":
    main()