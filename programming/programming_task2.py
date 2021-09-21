def matrix_output(matr):
    print("Matrix now is:")
    n=len(matr)
    for row in range(n):
        for col in range(n):
            print(matr[row][col],end=" ")
        print(" ")
matrix=[]
print("Enter the order of the matrix (n):")
try:
    n=int(input())
    for i in range(n):
        row=[]
        for j in range(n):
             print("element[",i,"][",j,"]=",end="")
             e=int(input())
             row.append(e)
        matrix.append(row)
    matrix_output(matrix)
    a=[]
    print("Enter m:")
    m=int(input())
    print("Enter the numbers:")
    for i in range(m):
        print("a[",i,"]=",end="")
        a.append(int(input()))
    for i in range(n):
        for j in range(n):
            if((i+j)%2==0):
                for k in range(m):
                    if(matrix[i][j]==a[k]):
                        matrix[i][j]=0
    matrix_output(matrix)
except ValueError:
    print("This is not valid!")