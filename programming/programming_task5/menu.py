import functions as f
import validation as v
import transaction as t
import collection as c
from datetime import date
import json

options={
    "1":f.add,
    "2":f.add_to_file,
    "3":f.remove,
    "4":f.remove_from_file,
    "5":f.edit,
    "6":f.edit_in_file,
    "7":f.sort,
    "8":f.search,
    "9":f.read,
    "0":0
    }

def menu():
    print("\n Enter 1 if you want to add new member to this collection,")
    print("enter 2 if you want to add it also to the file,")
    print("enter 3 if you want to remove member of this collection,")
    print("enter 4 if you want to remove it also from the file,")
    print("enter 5 if you want to edit some transaction,")
    print("enter 6 if you want to edit it also in the file,")
    print("enter 7 if you want to sort the collection,")
    print("enter 8 if you want to find something in collection,")
    print("enter 9 if you want to read the file,")
    print("enter 0 if you want to exit the program:")
    choice=v.choice_input(options)
    return choice

def menu1():
    print("\n Enter 1 if you want to rollback to previos state,")
    print("enter 2 if you want to return to state before this rolling back,")
    print("enter 3 if you want to rewrite this state in file,")
    print("enter 4 if you want to return to the main menu")
    choice=v.choice_input(options1)
    return choice

options1={
    '1':f.undo,
    '2':f.redo,
    '3':f.rewrite_in_file,
    '4':f.move
    }