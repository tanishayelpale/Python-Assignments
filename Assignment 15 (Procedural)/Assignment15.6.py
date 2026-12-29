#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns maximum
##                      element.
##  Input : 2 4 7 6
##  Output : 7
##  
####################################################################################################################

def MinNum(Curr_No,Next_No):
    if(Curr_No < Next_No):
        return Curr_No
    else:
        return Next_No

def reduceX(Task,Elements):

    if(len(Elements) == 0):
        return None

    Ret = Elements[0]

    for no in range(1,len(Elements)):
        Ret = Task(Ret,Elements[no])

    return Ret

def main():
    Data = []

    Size = int(input("Enter total elements : "))

    print("Enter elements : ")

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    RData = reduceX(MinNum,Data)

    print("Data after reduce : ",RData)
    
if __name__ == "__main__":
    main()