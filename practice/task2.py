import random

def MergeSort(array,operations):
    operations+=1#checking with if in next line
    if len(array)>1:
        middle=len(array)//2
        A=[]
        B=[]
        operations+=3#division and 2 new lists
        for i in range(len(array)-middle):
            A.append(array[i])
            operations+=1#append
        for i in range(middle):
            B.append(array[len(array)-middle+i])
            operations+=1#append
        operations+=MergeSort(A,operations)
        operations+=MergeSort(B,operations)
        ai=0#index for A list
        bi=0#index for B list
        k=0#index for merged array
        operations+=3#indexs
        while ai<len(A) and bi<len(B):
            if A[ai]<B[bi]:
                array[k]=A[ai]
                ai+=1
            else:
                array[k]=B[bi]
                bi+=1
            k+=1
            operations+=5#checking for while loop, one more for if, 2 in each part and k increasing
        operations+=1#one more checking before leaving the loop
        while ai<len(A):
            array[k]=A[ai]
            ai+=1
            k+=1
            operations+=4#check for loop, 3 more actions
        operations+=1#one more checking before leaving the loop
        while bi<len(B):
            array[k]=B[bi]
            bi+=1
            k+=1
            operations+=4#check for loop, 3 more actions
        operations+=1#one more checking before leaving the loop
    return operations

def chackIfLess(a,b):
    if(b<a):
        t=a
        a=b
        b=t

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

def setDiapason(a,b):
    print("Enter the diapason for list elements:")
    isValid=0
    while isValid==0:
        try:
            print("a=",end='')
            a=int(input())
            print("b=",end='')
            b=int(input())
            isValid=1
        except ValueError:
            print("This is not int! Try again, please:")
    chackIfLess(a,b)

def enterList(l):
    n=setListSize()
    for i in range(n):
        isValid=0
        while isValid==0:
            try:
                print("element[",i,"]=",end="")
                e=int(input())
                isValid=1
            except ValueError:
                print("This is not int! Try again, please:")
        l.append(e)

def randList(l):
    n=setListSize()
    a=b=0
    setDiapason(a,b)
    for i in range(n):
        e=random.randint(a,b)
        l.append(e)
   
def menu():
    print("Enter 1 if you want to write your own list,")
    print("enter 2 if you want it to be made of random numbers,")
    print("enter 0 if you want to exit the program:")
    choice=input()
    while choice!='1' and choice!='2' and choice!='0':
        print("The symbol is inwalid! \n Enter one of the symbols suggested above:")
        choice=input()
    return choice

choice=menu()
while choice!='0':
    l=[]
    if choice=='1':
        enterList(l)
    else:
        randList(l)
    print("List is: ",l)
    ops=0
    ops=MergeSort(l,ops)
    print("List is after sorting: ",l)
    print(ops," operations were used.")
    choice=menu()