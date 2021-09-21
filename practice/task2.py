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
MayEnd=0
while MayEnd==0:
    print("Enter the number of elements in list(n):")
    try:
        n=int(input())
        l=[]
        print("Enter '1', if you want to write your own list elements, and '0' if no:")
        choice=int(input())
        if(choice==1):
            for i in range(n):
                print("element[",i,"]=",end="")
                e=int(input())
                l.append(e)
        else:
            print("Enter the diapason for list elements:")
            print("a=",end='')
            a=int(input())
            print("b=",end='')
            b=int(input())
            if(b<a):
                t=a
                a=b
                b=t
            for i in range(n):
                 e=random.randint(a,b)
                 l.append(e)
        print("List is: ",l)
        ops=0
        ops=MergeSort(l,ops)
        print("List is after sorting: ",l)
        print(ops," operations were used")
    except ValueError:
        print("This is invalid!")
    print("If the programm may end, enter '1', if you have another list to sort, enter '0'")
    try:
        MayEnd=int(input())
    except ValueError:
        print("This is invalid!")