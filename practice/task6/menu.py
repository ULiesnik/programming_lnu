import validation as v
import functions as f

events={
    "1":f.insert1,
    "2":f.insert2,
    "3":f.insert,
    "4":f.remove,
    "5":f.removeFew,
    "0":0
    }

def e_menu():
    print("\n Enter:")
    print("1 to insert random numbers,")
    print("2 to read numbers from file,")
    print("3 to enter numbers with iterator,")
    print("4 to remove element,")
    print("5 to remove few elements,")
    print("0 to exit:")
    choice=v.choice_input(events)
    return choice