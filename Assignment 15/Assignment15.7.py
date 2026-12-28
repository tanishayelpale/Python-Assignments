#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using filter() which accepts list of strings and returns list of 
##                      strings having length greater than 5.
##  Input : Java Python Variable Dictionary
##  Output : Variable Dictionary
##  
####################################################################################################################

StrLength = lambda Sval: (len(Sval) > 5)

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

    FData = list(filterX(StrLength,Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()