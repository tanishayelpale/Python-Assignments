#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using filter() which accepts list of numbers and returns count of 
##                      even numbers.
##  Input : 2 7 12 15 4
##  Output : 3
##  
####################################################################################################################

def CntEven(No):
    return (No % 2 == 0)

def filterX(Task,Elements):
    Count = 0

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Count = Count + 1
     
    return Count

def main():
    Size = int(input("Enter total numbers : "))

    Data = []

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    FData = filterX(CntEven,Data)

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()