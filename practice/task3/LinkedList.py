import random
import functions as f
class node:

    def __init__(self, value, next=None):
        self.value=value
        self.next=next

class linkedList:

    def __init__(self):
        self.head=None

    def add(self, value):
        addition=node(value)
        if(self.head):
            current=self.head
            while(current.next):
                current=current.next
            current.next=addition
        else:
            self.head=addition

    def insert(self, value, position):
        addition=node(value)
        if(self.head):
            current=self.head
            for i in range(position-1):
                if(current.next):
                    current=current.next
                else:
                    break
            temp=current.next
            current.next=addition
            current.next.next=temp
        else:
            self.head=addition

    def enter(self):
        n=f.setListSize()
        for i in range(n):
            isValid=0
            while isValid==0:
                try:
                    print("element[",i,"]=",end="")
                    e=int(input())
                    isValid=1
                except ValueError:
                    print("This is not int! Try again, please:")
            self.add(e)

    def rand(self):
        n=f.setListSize()
        print("Enter the diapason for list elements:")
        isValid=0
        while isValid==0:
            try:
                print("a=",end='')
                a=int(input())
                print("b=",end='')
                b=int(input())
                if b<a:
                    t=a
                    a=b
                    b=t
                isValid=1
            except ValueError:
                print("This is not int! Try again, please:") 
        for i in range(n):
            e=random.randint(a,b)
            self.add(e)

    def remove(self, position):
        if(self.head):
            if(position==0):
                self.head=None
            elif position>0:
                current=self.head
                for i in range(position-1):
                    if(current.next):
                        current=current.next
                    else:
                        return
                temp=current.next
                current.next=temp.next
                del temp

    def lengh(self):
        if(self.head):
            l=1
            current=self.head
            while(current.next):
                current=current.next
                l+=1
            return l
        return 0

    def output(self):
        if(self.head):
            print("List is:")
            print(self.head.value)
            current=self.head
            while(current.next):
                current=current.next
                print(current.value)
        else:
            print("This list is empty")

    def onPosValue(self,position):
        if(self.head):
            if(position==0):
                return self.head.value
            elif position>0:
                current=self.head
                for i in range(position):
                    if(current.next):
                        current=current.next
                    else:
                        print("Position is out of range")
                        return 0
                return current.value

    def average(self,k,pos):
        if k<=self.lengh() or k>0:
            if(pos<self.lengh()):
                sum=0
                for i in range(k):
                    sum+=self.onPosValue(pos+i)
                return sum/k
        else:
            print("k is out of range")   
   
    def findNum(self,k):
        pos=0
        maxAverage=self.average(k,pos)
        for i in range(self.lengh()-k):
            propose=self.average(k,pos+1)
            if maxAverage<propose:
                maxAverage=propose
                pos=i+1
        return pos
