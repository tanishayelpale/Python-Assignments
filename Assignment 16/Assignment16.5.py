#####################################################################################################################
##  
##  Problem Statement : Write a program which display 10 to 1 On Screen
##                      
##  Output : 10 9 8 7 6 5 4 3 2 1
##
##################################################################################################################

def Reverse():
    numbers = []
    for i in range(10,0,-1):
        numbers.append(i)
    return numbers

def main():

    Result = Reverse()
    for no in Result:
        print(no,end = " ")

if __name__ == "__main__":
    main()