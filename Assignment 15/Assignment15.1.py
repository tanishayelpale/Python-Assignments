#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using map() which accepts list of numbers and returns list of squares
##                      of each number.
##  Input : 2 3 4 5    
##  Output : 4 9 16 25
##  
####################################################################################################################

Square = lambda No : No ** 2

def mapX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
    return Result

def main():
    Data = []
    Size = int(input("Enter total numbers : "))

    print("Enter elements : ")

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    MData = (mapX(Square,Data))

    print("Data after map : ",MData)

if __name__ == "__main__":
    main()
