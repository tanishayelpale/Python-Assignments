#####################################################################################################################
##  
##  Problem Statement : Write a program which accept N numbers from user and store it into list. Return addition of 
##                      all elements from that List.
##                     
##  Input : Number of elements : 6
##  Input elements : 13 5 45 7 4 56
##  Output : 130
##
####################################################################################################################

def Addition(Curr_Num,Next_Num):
    Result = 0
    Result = Curr_Num + Next_Num
    return Result

def main():
    Data  = []
    Size = int(input("Enter total elements : "))

    print("Enter elements : ")

    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    print(Data)

    Answer = 0
    for no in Data:
        Answer = Addition(Answer,no)

    print("Addition is : ",Answer)

if __name__ == "__main__":
    main()
