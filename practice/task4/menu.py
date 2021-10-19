import LinkedList as L
import functions as f
import validation as v

options={
    '1':f.enter,
    '2':f.rand,
    '3':f.enterIter,
    '4':f.enterGenerate,
    '5':f.randGenerate,
    '0':0
    }
options2={
    "1":f.insert,
    "2":f.remove,
    "3":f.maxAverageSearchAndOutput,
    "0":0
    }

def menu():
    print("Enter 1 if you want to write your own list,")
    print("enter 2 if you want it to be made of random numbers,")
    print("enter 3 if you want to use iterator to fill it,")
    print("enter 4 if you want to use generator to fill it,")
    print("enter 5 if you want it to fill it with random numbers using generator,")
    print("enter 0 if you want to exit the program:")
    choice=v.choice_input(options)
    return choice

def menu2():
    print("Enter 1 if you want to add some element,")
    print("enter 2 if you want to remove some element,")
    print("enter 3 if you want to find the biggest average of k elements standing in a row,")
    print("enter 0 if you want to go back to the main menu:")
    choice=v.choice_input(options2)
    return choice
