import menu as m
import validation as v

class Subject():

    def __init__(self,data):
        self.last=None
        self.data=data
        self.state=None
        self.pos=None
        self.observers=[]

    def attach(self,observer):
        self.observers.append(observer)

    def detach(self,obsever):
        self.observers.remove(observer)

    def notify(self):
        for observer in self.observers:
            observer.update(self)

    def do_something(self,event):
        self.last=self.data.list_as_str()
        self.pos=m.events[event](self.data)
        self.state=event


class Observer:

    def __init__(self, file):
        self.file=file
   
    def update(self,subject):
        pass

class AddingObserver(Observer):
    
    def update(self, subject):
        if subject.state=='1' or subject.state=='2' or subject.state=='3':
            message='Event "Add" (old list: '+subject.last+", new list: "+subject.data.list_as_str()
            message+=", added "+str(subject.pos[0])+" element(s) on position "+str(subject.pos[1])+")\n"
            with open(self.file,'a') as F:
                F.write(message)

class RemovingObserver(Observer):
    
    def update(self, subject):
        if subject.state=='4' or subject.state=='5':
            message='Event "Remove" (old list: '+subject.last+", new list: "+subject.data.list_as_str()
            message+=", removed "+str(subject.pos[0])+" element(s) from position "+str(subject.pos[1])+")\n"
            with open(self.file,'a') as F:
                F.write(message)
                