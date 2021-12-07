import LinkedList as L
import validation as v

def remove(l):
    pos=v.positive_num_less_than_n("enter the position (must be positive and less than list length):",l.length())
    l.remove(pos)
    l.output()
    return 1, pos

def removeFew(l):
    pos=v.positive_num_less_than_n("enter the position (must be positive and less than list length):",l.length())
    num=v.positive_num_less_than_n("enter the number of elements:",l.length()-pos)
    l.removeFew(pos,num)
    l.output()
    return num, pos

def insert(l):
    new_list=L.LinkedList()
    pos=v.positive_num_less_than_n("Enter position:", l.length())
    n=v.positive_num_input("Enter the number of elements to insert (must be positive):")
    new_list.enterWithIterator(n)
    l.insertList(new_list,pos)
    l.output()
    return n, pos

def insert1(l):
    new_list=L.LinkedList()
    pos=v.positive_num_less_than_n("Enter position:", l.length())
    n=v.positive_num_input("Enter the number of elements to insert (must be positive):")
    print("Enter the diapason for elements:")
    a=v.num_input("a:") 
    b=v.num_input("b:")
    new_list.generate(n,a,b)
    l.insertList(new_list,pos)
    l.output()
    return n, pos

def insert2(l):
    new_list=L.LinkedList()
    pos=v.positive_num_less_than_n("Enter position:", l.length())
    file=v.file_name_input()
    new_list.read(file)
    n=new_list.length()
    l.insertList(new_list,pos)
    l.output()
    return n, pos



    
    