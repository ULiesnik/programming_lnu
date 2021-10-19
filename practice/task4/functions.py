import LinkedList as L
import validation as v
def maxAverageSearchAndOutput(l):
    k=v.positive_num_less_than_n("Enter 0<k<n:", l.length())
    l.maxAverageSearchAndOutput(k)

def enter(l):
    l.enter()
    l.output()

def rand(l):
    n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
    print("Enter the diapason for list elements:")
    a=v.num_input("a:") 
    b=v.num_input("b:")
    l.rand(n,a,b)
    l.output()

def randGenerate(l):
    n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
    print("Enter the diapason for list elements:")
    a=v.num_input("a:") 
    b=v.num_input("b:")
    l.generate(n,a,b)
    l.output()

def enterGenerate(l):
    n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
    l.generate(n)
    l.output()

def enterIter(l):
    n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
    l.enterWithIterator(n)
    l.output()

def remove(l):
    pos=v.positive_num_less_than_n("enter the position (must be positive and less than list length):",l.length())
    l.remove(pos)
    l.output()

def insert(l):
    val=v.num_input("enter the value:")
    pos=v.positive_num_less_than_n("enter the position (must be positive and no more than list length):",l.length()+1)
    l.insert(val,pos)
    l.output()