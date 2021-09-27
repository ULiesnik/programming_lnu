import LinkedList as L
import functions as f
choice=f.menu()
while choice!='0':
    l=L.linkedList()
    if choice=='1':
        l.enter()
    else:
        l.rand()
    l.output()
    k=f.SetKLessThanN(l.lengh())
    number=l.findNum(k)
    print(number)
    print(l.average(k,number), end=" ")
    print("is the biggest average of  k list members standing in a row")
    choice=f.menu()
