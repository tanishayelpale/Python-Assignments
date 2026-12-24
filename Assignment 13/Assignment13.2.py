#####################################################################################################################
##  
##  Problem Statement : Write a program which accepts radius of circle and prints area.
##  Input : Enter a radius : 2        
##  Output : Area of circle is : 4.0
##
####################################################################################################################

def AreaCircle(Radius,PI = 3.14):
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Rnum = float(input("Enter radius of circle : "))

    Answer = AreaCircle(Rnum)
    print("Area of circle is : ",Answer)

if __name__ == "__main__":
    main()