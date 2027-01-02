#####################################################################################################################
##  
##  Problem Statement : Write a program which accept N numbers from user and store it into list. Return Minimum number 
##                      from that List.
##                       
##  Input : Number of elements : 7
##  Input elements : 13 5 45 7 4 56 34
##  Output : 5
##
####################################################################################################################

def MinNum(Curr_Num,Next_Num):
    if(Curr_Num < Next_Num):
        return Curr_Num
    else:
        return Next_Num

def main():
    Data = []
    Size = int(input("Enter total elements : "))

    print("Enter elements : ")
    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    print(Data)

    Answer = Data[0]
    for no in Data:
        Answer = MinNum(Answer,no)

    print("Minimum number is : ",Answer)

if __name__ == "__main__":
    main()