import LinkedList as L
import menu as m
import observer as o

l=L.LinkedList()
subject=o.Subject(l)
obs1=o.AddingObserver("Events1.txt")
obs2=o.RemovingObserver("Events1.txt")
subject.attach(obs1)
subject.attach(obs2)
choice=m.e_menu()
while choice!='0':
    subject.do_something(choice)
    subject.notify()
    choice=m.e_menu()

