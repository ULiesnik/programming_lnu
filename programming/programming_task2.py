def list_input(l):
    is_valid=0
    while is_valid==0:
        try:
            m=-1
            while m<=0:
                print("Enter the size of the list (m must be positive!):")
                m=int(input())
            print("Enter the numbers:")
            for i in range(m):
                print("a[",i,"]=",end="")
                l.append(int(input()))
                is_valid=1
        except ValueError:
            print("This is not valid! Try again please:")

def matrix_input(matrix):
    is_valid=0
    while is_valid==0:
        try:
            n=-1
            while n<=0:
                print("Enter the order of the matrix (n must be positive!):")
                n=int(input())
            for i in range(n):
                row=[]
                for j in range(n):
                    print("element[",i,"][",j,"]=",end="")
                    e=int(input())
                    row.append(e)
                matrix.append(row)
            is_valid=1
        except ValueError:
            print("This is not valid! Try again please:")

def matrix_output(matr):
    print("Matrix now is:")
    n=len(matr)
    for row in range(n):
        for col in range(n):
            print(matr[row][col],end=" ")
        print(" ")

def solve_the_task(matrix,l):
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if((i+j)%2==0):
                for k in range(len(l)):
                    if(matrix[i][j]==l[k]):
                        matrix[i][j]=0

def menu():
    print("Enter 1 if you want continue, enter 0 if no:")
    choice=input()
    while choice!='1' and choice!='0':
        print("The symbol is inwalid! \n Enter 1 if you want continue, enter 0 if no")
        choice=input()
    return choice

while menu()=='1':
    matrix=[]
    a=[]
    matrix_input(matrix)
    matrix_output(matrix)
    list_input(a)
    solve_the_task(matrix,a)
    matrix_output(matrix)