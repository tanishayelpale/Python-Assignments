#####################################################################################################################
##  
##  Problem Statement : Write a program which accept name from user and display first 10 even numbers on screen.
##
##  Output : 2 4 6 8 10 12 14 18 20
##
##################################################################################################################

def EvenNum(No):
    Result = []
    for i in range(1,No + 1):
        Result.append(i * 2)
    return Result

def main():
    Ans = EvenNum(10)
    for no in Ans:
        print(no,end=" ") 
if __name__ == "__main__":
    main()