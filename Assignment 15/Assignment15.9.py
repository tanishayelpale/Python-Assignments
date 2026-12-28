#####################################################################################################################
##  
##  Problem Statement : Write a lambda function using reduce() which accepts list of numbers and returns product of 
##                      all elements.
##  Input : 2 3 5
##  Output : 30
##  
####################################################################################################################

Product = lambda Curr_Num,Next_Num : (Curr_Num * Next_Num)

def reduceX(Task,Elements):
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

    RData = reduceX(Product,Data)

    print("Data after reduce : ",RData)

if __name__ == "__main__":
    main()