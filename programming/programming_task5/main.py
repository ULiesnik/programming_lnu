import functions as f
import validation as v
import transaction as t
import collection as c
import menu as m
import memento
from datetime import date
import json

collect=c.Collection()
collect.read_from_file("TextFile2.txt")
collect.print()
ordinator=memento.Ordinator(collect.copy())
mementos=memento.Caretaker(ordinator)
mementos.add()
choice=m.menu()
while choice!='0':
    m.options[choice](collect)
    ordinator.set_state(collect.copy())
    while True:
        mementos.print_history()
        choice1=m.menu1()
        m.options1[choice1](mementos)
        if choice1=='4':
            break
    mementos.add()
    choice=m.menu()
