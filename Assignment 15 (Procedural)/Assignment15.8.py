#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using filter() which accepts list of strings and returns list of 
##                      strings having length greater than 5.
##  Input : Java Python Variable Dictionary
##  Output : Variable Dictionary
##  
####################################################################################################################

def ChkDivisible(No):
    return((No % 3 == 0) and (No % 5 == 0))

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

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()