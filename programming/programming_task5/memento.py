import functions as f
import validation as v
import transaction as t
import collection as c
import menu as m
from datetime import date, datetime
import json

class Memento:
    def __init__(self,state):
        self.state=state
        self.date=str(datetime.now())

    def get_state(self):
        return self.state

    def get_date(self):
        return self.date

    def get_name(self):
        return self.date+" : "+str(len(self.state.array))+" transactions: ("+self.state.names_as_str()[0:30]+"...)"

class Ordinator:
    state=None

    def __init__(self, state):
        self.state=state

    def save(self):
        return Memento(self.state)

    def restore(self,memento):
        self.state=memento.get_state()

    def set_state(self,state):
        self.state=state

class Caretaker:

    def __init__(self, ordinator):
        self.mementos=[]
        self.undo_history=[]
        self.ordinator=ordinator

    def add(self):
        self.mementos.append(self.ordinator.save())

    def undo(self):
        if not len(self.mementos):
            print("There is no memento to restore")
            return False
        memento=self.mementos.pop()
        last=self.ordinator.save()
        self.ordinator.restore(memento)
        self.undo_history.append(last)
        return True

    def redo(self):
        if not len(self.undo_history):
            print("There is no memento to restore")
            return False
        memento=self.undo_history.pop()
        last=self.ordinator.save()
        self.ordinator.restore(memento)
        self.mementos.append(last)
        return True
    
    def move_on(self):
        self.undo_history=[]

    def print_ordinator_state(self):
        self.ordinator.state.print()

    def print_history(self):
        if len(self.mementos):
            print("History now is:")
            for memento in self.mementos:
                print(memento.get_name())
