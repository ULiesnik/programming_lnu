def setListSize():
    isValid=0
    while isValid==0:
        try:
            n=-1
            while n<=0:
                print("Enter the number of elements in list (n must be positive):")
                n=int(input())
            isValid=1
        except ValueError:
            print("This is not valid! Try again please:")
    return n  

def SetKLessThanN(n):
    print("Enter 0<k<n:")
    isValid=0
    while isValid==0:
        try:
            print("k=",end='')
            k=int(input())
            if k<n and k>0:
                isValid=1
            else:
                print("k must be less than n and possitive. Try again,please:")
        except ValueError:
            print("This is not int! Try again, please:")
    return k

def menu():
    print("Enter 1 if you want to write your own list,")
    print("enter 2 if you want it to be made of random numbers,")
    print("enter 0 if you want to exit the program:")
    choice=input()
    while choice!='1' and choice!='2' and choice!='0':
        print("The symbol is inwalid! \n Enter one of the symbols suggested above:")
        choice=input()
    return choice
