#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using map() which accepts list of numbers and returns list of odd
##                      numbers.
##  Input : 2 9 4 9 16 21
##  Output : 3 9 21
##  
####################################################################################################################

def CheckOdd(No):
    return (No % 2 != 0)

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

    print("Enter elements : ",Data)

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    FData = list(filterX(CheckOdd,Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()