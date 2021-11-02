import LinkedList as L
import functions as f
import validation as v
import menu as m
import strategy as s
l=L.LinkedList()
context=s.Context(s.Strategy1)
choice=m.menu()
while choice!='0':
    strategy=m.strategies[choice]()
    context.strategy_set(strategy)
    context.use_strategy(l)
    choice1=m.menu1()
    while choice1!='0':
        m.options[choice][choice1](l)
        choice1=m.menu1()
    choice=m.menu()

