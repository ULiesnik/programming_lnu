import validation as v
import transaction as t
import collection as c
from datetime import date
import json

def read(C):
    file=v.file_name_input()
    C.read_from_file(file)
    C.print()

def sort(C):
    field=v.value_set()("Enter field for sorting:")
    while not field in C.array[0].__dict__:
         field=v.value_set()("There is no such field in transaction class! Enter field for sorting again:")
    C.sort(field)
    print("Collection is sorted")
    C.print()

def add(C):
    C.new_member_input()
    C.print()

def add_to_file(C):
    file=v.file_name_input()
    C.add_member_to_file(file)
    C.print()

def search(C):
    value=v.value_set()("Enter value you are looking for:")
    C.search(value)

def remove(C):
    value=v.value_set()("Enter identificator of transaction you want to remove:")
    C.remove_member(value)

def remove_from_file(C):
    file=v.file_name_input()
    value=v.value_set()("Enter identificator of transaction you want to remove:")
    C.remove_from_file(file,value)

def edit(C):
    value=v.value_set()("Enter identificator of transaction you want to edit:")
    C.edit(value)

def edit_in_file(C):
    file=v.file_name_input()
    value=v.value_set()("Enter identificator of transaction you want to edit:")
    C.edit_in_file(file,value)

def undo(mementos):
    if mementos.undo():
        mementos.print_ordinator_state()

def redo(mementos):
    if mementos.redo():
        mementos.print_ordinator_state()

def rewrite_in_file(mementos):
    file=v.file_name_input()
    collect=mementos.ordinator.state
    collect.write_to_file(file)

def move(mementos):
    mementos.move_on()
