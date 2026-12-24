#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts length and width of rectangle and prints area.
##  Input : Enter a length : 2
##          Enter a width : 4          
##  Output : Area of rectangle is : 8.0
##
####################################################################################################################

def AreaReactangle(Length,Width):
    Result = None
    Result = Length * Width
    return Result

def main():
    Lnum = float(input("Enter a length : "))
    Wnum = float(input("Enter a Width : "))

    Answer = AreaReactangle(Lnum,Wnum)
    print("Area of rectangle is : ",Answer)

if __name__ == "__main__":
    main()
