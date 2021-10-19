import LinkedList as L
import functions as f
import validation as v
import menu as m
choice=m.menu()
while choice!='0':
    l=L.LinkedList()
    m.options[choice](l)
    choice2=m.menu2()
    while choice2!='0':
        m.options2[choice2](l)
        choice2=m.menu2()
    choice=m.menu()

