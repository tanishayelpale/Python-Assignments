#####################################################################################################################
##  
##  Problem Statement : Write a program which accept N numbers from user and store it into list. Return addition of 
##                      all prime numbers from that List. Main python file accepts N numbers from user and pass each 
##                      number to ChkPrime() function which is part of our user defined module named as MarvrllousNum.
##                      Name of thr function from main python file Should be ListPrime().     
##                      from that List. 
##                       
##  Input : Number of elements : 7
##  Input elements : 13 5 45 7 4 56 34
##  Output : 56
##
####################################################################################################################

from MarvellousNum import ChkPrime

def ListPrime(Data):
    Sum = 0
    Prime = []
    FoundPrime = False

    for no in Data:
        if(ChkPrime(no) == True):
            Prime.append(no)
            Sum = Sum + no
            FoundPrime = True

    if(FoundPrime == True):
        return Sum,Prime
    else:
        return None

def main():
    Data = []
    Size = int(input("Enter total elements : "))

    print("Enter elements : ")
    for i in range(Size):
        Values = int(input())
        Data.append(Values)

    print("Input elements : ",Data)

    Result,PrimeNumbers = ListPrime(Data)

    if(Result is not None):
        print("Prime numbers from list are : ",PrimeNumbers)
        print("Addition of prime number is: ",Result)
    else:
        print("There is no prime number in list.")
    

if __name__ == "__main__":
    main()