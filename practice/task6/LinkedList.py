import random
import functions as f
import validation as v
import iterator as it
class Node:

    def __init__(self, value, next=None):
        self.value=value
        self.next=next

class LinkedList:

    def __init__(self):
        self.head=None

    def __iter__(self):
        return it.LinkedListIterator(self.head)

    def Iterator(self,n):
        self.head=Node(v.num_input("element[0]:"))
        current=next(iter(self))
        for i in range(n-1):
            current.next=Node(v.num_input("element["+str(i+1)+"]:"))
            current=current.next
        return iter(self)

    def randIterator(self,n,a,b):
        a,b=v.chackIfLess(a,b)
        self.head=Node(random.randint(a,b))
        current=next(iter(self))
        for i in range(n-1):
            current.next=Node(random.randint(a,b))
            current=current.next
        return iter(self)

    def randomGenerator(self,n,a,b):
        a,b=v.chackIfLess(a,b)
        for i in range(n):
            yield Node(random.randint(a,b))

    def enterGenerator(self,n):
        for i in range(n):
            yield Node(v.num_input("element["+str(i)+"]:"))

    def enterWithIterator(self,n,a=None,b=None):
        if a==b==None:
            data=self.Iterator(n)
        else:
            data=self.randIterator(n,a,b)
        self.setData(data)

    def generate(self,n,a=None,b=None):
        if a==b==None:
            data=self.enterGenerator(n)
        else:
            data=self.randomGenerator(n,a,b)
        self.setData(data)

    def setData(self,data):
        self.head=next(data)
        current=self.head
        for node in data:
            current.next=node
            current=current.next

    def length(self):
        l=0
        for item in self:
            l+=1
        return l

    def output(self):
        if(self.head):
            print("List is:")
            for item in self:
                print(item.value)
        else:
            print("This list is empty")

    def list_as_str(self):
        list='['
        if(self.head):
            for item in self:
                list+=str(item.value)+' '
        list+=']'
        return list

    def add(self, value):
        pos=self.length()
        self.insert(value, pos)

    def insert(self, value, position):
        addition=Node(value)
        if(self.head):
            if position==0:
                temp=self.head
                self.head=addition
                self.head.next=temp
            elif position>0:
                current=self.findPlace(position)
                temp=current.next
                current.next=addition
                current.next.next=temp
        else:
            self.head=addition

    def insertList(self,addition,position):
        if(self.head):
            if position==0:
                temp=self.head
                self.head=addition.head
                current=self.head
                for i in range(addition.length()-1):
                    current=current.next
                current.next=temp
            elif position>0:
                current=self.findPlace(position)
                temp=current.next
                current.next=addition.head
                for item in addition:
                    current=current.next
                current.next=temp
        else:
            self.head=addition.head

    def read(self, file):
        with open(file,"r") as F:
            l=F.read().split(' ')
        for item in l:
            try:
                self.add(int(item))
            except ValueError:
                pass

    def remove(self, position):
        if(self.head):
            if(position==0):
                temp=self.head
                self.head=temp.next
            elif position>0:
                current=self.findPlace(position)
                temp=current.next
                current.next=temp.next
            del temp

    def removeFew(self, position,n):
        if(self.head):
            if(position==0):
                for i in range(n-1):
                    temp=self.head
                    self.head=temp.next
                    del temp
            elif position>0:
                current=self.findPlace(position)
                for i in range(n):
                    temp=current.next
                    current.next=temp.next
                    del temp

    def findPlace(self,position):
        current=self.head
        for i in range(position-1):
            if(current.next):
                current=current.next
            else:
                break
        return current



