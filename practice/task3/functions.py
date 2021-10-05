import LinkedList as L
import validation as v

def maxAverageSearchAndOutput(l):
    l.maxAverageSearchAndOutput()

def enter(l):
    l.enter()
    l.output()

def rand(l):
    l.rand()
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