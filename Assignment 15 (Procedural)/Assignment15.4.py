#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns addition of
##                      all elements.
##  Input : 1   2   3   4   5
##  Output : 15
##  
####################################################################################################################

def Addition(Curr_Num,Next_Num):
    return (Curr_Num + Next_Num)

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

    RData = reduceX(Addition,Data)

    print("Data after reduce : ",RData)

if __name__ == "__main__":
    main()