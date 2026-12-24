#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts marks and displays grade.
##  Conditions :  Marks >= 75 ->  Distinction
##                Marks >= 60 ->  First Class                
##                Marks >= 50 ->  Second Class
##                Marks <  50 ->  Fail
##
####################################################################################################################

def Grade(Marks): 
    if(Marks >= 75):
        return 1
    elif(Marks >= 60):
        return 2
    elif(Marks >= 50):
        return 3
    else:
        return 4

def main():
    No = int(input("Enter your marks : "))

    Ans = Grade(No)

    if(Ans == 1):
        print("Distinction")
    elif(Ans == 2):
        print("First Class")
    elif(Ans == 3):
        print("Second Class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()
    