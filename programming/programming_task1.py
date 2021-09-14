def average(l,k,num):
    sum=0
    for i in range(k):
        sum+=l[num+i]
    return sum/k
def find_num(l,k):
    num=0
    max_a=average(l,k,0)
    for i in range(len(l)-k-1):
        if average(l,k,i+1)>max_a:
            max_a=average(l,k,i+1)
            num=i+1
    return num
print("Enter the number of members in list (n):")
try:
    n=int(input())
    print("Enter list members:")
    list=[]
    try:
        for i in range(n):
            list.append(int(input()))
        print("Enter k (k<n):")
        try:
            k=int(input())
            if k<n:
                number=find_num(list,k)
                print("The number searched is", end=" ")
                print(number)
                print(average(list,k,number), end=" ")
                print("is the biggest average of  k list members standing in a row.")
            else:
                print("k must be less than n!")
        except ValueError:
            print("k is not valid!")
    except ValueError:
        print("some of the list members is not valid!")
except ValueError:
    print("n is not valid!")
