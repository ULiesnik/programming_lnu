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
    field=v.str_input("Enter field for sorting:")
    while not field in C.array[0].__dict__:
         field=v.str_input("There is no such field in transaction class! Enter field for sorting again:")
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
    value=v.str_input("Enter value you are looking for:")
    C.search(value)

def remove(C):
    value=v.str_input("Enter identificator of transaction you want to remove:")
    C.remove_member(value)

def remove_from_file(C):
    file=v.file_name_input()
    value=v.str_input("Enter identificator of transaction you want to remove:")
    C.remove_from_file(file,value)

def edit(C):
    value=v.str_input("Enter identificator of transaction you want to edit:")
    C.edit(value)

def edit_in_file(C):
    file=v.file_name_input()
    value=v.str_input("Enter identificator of transaction you want to edit:")
    C.edit_in_file(file,value)
