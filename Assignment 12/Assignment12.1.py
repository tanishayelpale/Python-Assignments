#####################################################################################################################
##  
##  Problem Statement : Write a program which acceptes one character and checks whether it is vowel or consonant.
##  Input : a
##  Output : Vowel
##
####################################################################################################################


def ChkVwlCons(char):

    if char in ("a","e","i","o","u","A","E","I","O","U"):
        return True
    else:
        return False
    
def main():
    Alphabet = str(input("Enter a character you want to check : "))

    Answer = ChkVwlCons(Alphabet)

    if(Answer == True):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()
