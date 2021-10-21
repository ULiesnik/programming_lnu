import functions as f
import validation as v
import transaction as t
import collection as c
import menu as m
from datetime import date
import json

collect=c.Collection()
collect.read_from_file("TextFile2.txt")
collect.print()
choice=m.menu()
while choice!='0':
    m.options[choice](collect)
    choice=m.menu()
