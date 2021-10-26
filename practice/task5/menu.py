import LinkedList as L
import functions as f
import validation as v
import strategy as s

strategies={
    '1':s.Strategy1,
    '2':s.Strategy2,
    '0':0
    }

def menu():
    print("\n Enter:")
    print("1 to use strategy 1 (inserting with iter),")
    print("2 to use strategy 2 (inserting from file),")
    print("0 to exit:")
    choice=v.choice_input(strategies)
    return choice
    
def menu1():
    print("\n Enter:")
    print("3 to generate new data,")
    print("4 to remove element,")
    print("5 to remove a few elements,")
    print("6 to find the biggest average of k elements standing in a row,")
    print("7 to print current list")
    print("0 to use any strategy, change it or exit:")
    choice=v.choice_input(ops1)
    return choice

ops1={
    "3":f.insert1,
    "4":f.remove,
    "5":f.removeFew,
    "6":f.maxAverageSearchAndOutput,
    "7":f.out,
    "0":0
    }

ops2={
    "3":f.insert2,
    "4":f.remove,
    "5":f.removeFew,
    "6":f.maxAverageSearchAndOutput,
    "7":f.out,
    "0":0
    }

options={
    "1":ops1,
    "2":ops2,
    }