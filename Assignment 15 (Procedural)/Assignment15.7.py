#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns maximum
##                      element.
##  Input : 2 4 7 6
##  Output : 7
##  
####################################################################################################################

def Strlength(Sval):
    return (len(Sval) > 5)

def filterX(Task,Elements):
    Result = []

    for item in Elements:
        Ret = Task(item)
        
        if(Ret == True):
            Result.append(item)

    return Result

def main():
    Data = []

    Size = int(input("Enter total elements : "))

    print("Enter elements : ")

    for i in range(Size):
        Values = str(input())
        Data.append(Values)

    FData = list(filterX(Strlength,Data))

    print("Data after filter :",FData)


if __name__ == "__main__":
    main()