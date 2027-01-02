#####################################################################################################################
##  
##  Problem Statement : Write a program which accept N numbers from user and store it into list. Return Maximum number 
##                      from that List. 
##                       
##  Input : Number of elements : 7
##  Input elements : 13 5 45 7 4 56 34
##  Output : 56
##
####################################################################################################################

def FrequencyNum(Data,SearchVal):
    Count = 0
    for no in Data:
        if(no == SearchVal):
            Count = Count + 1
    return Count

def main():
    Data = []
    Size = int(input("Enter total elements : "))

    print("Enter elements : ")
    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    print(Data)

    Target = int(input("Enter a element you want to search : "))

    Answer = FrequencyNum(Data,Target)

    print("Frequency of number is : ",Answer)


if __name__ == "__main__":
    main()

