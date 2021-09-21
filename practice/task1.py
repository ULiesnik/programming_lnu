def get_coef(n):
    if n==1:
        return 0;
    else:
        return (get_coef(n-1)+0.5)/2
def solve(n):
    return (2**n)*(1-get_coef(n))
def is_valid(n):
    return n>=1 and n<=1000
print("Enter int N(1<=N<=1000):")
try:
    N=int(input())
    if is_valid(N):
        print(solve(N),end='')
        print(" lines of '0' and '1' in lenght ",end='')
        print(N,end='')
        print(" don't have any '1' suborder")
    else:
        print("This number is out of range!")
except ValueError:
    print("This is not int number!")

