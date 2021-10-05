import random
import functions as f
import validation as v
class Node:

    def __init__(self, value, next=None):
        self.value=value
        self.next=next

class LinkedList:

    def __init__(self):
        self.head=None

    def add(self, value):
        pos=self.length()
        self.insert(value, pos)

    def insert(self, value, position):
        addition=Node(value)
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
        n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
        for i in range(n):
            condition="element["+str(i)+"]:"
            self.add(v.num_input(condition))

    def rand(self):
        n=v.positive_num_input("Enter the number of elements in list (n must be positive):")
        print("Enter the diapason for list elements:")
        a=v.num_input("a:") 
        b=v.num_input("b:")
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

    def length(self):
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
        else:
            print("The list is empty!")
            return 0

    def average(self,k,pos):
        if k<=self.length() or k>0:
            if(pos<self.length()):
                sum=0
                for i in range(k):
                    sum+=self.onPosValue(pos+i)
                return sum/k
        else:
            print("k is out of range")   
   
    def findPos(self,k):
        pos=0
        maxAverage=self.average(k,pos)
        for i in range(self.length()-k):
            propose=self.average(k,pos+1)
            if maxAverage<propose:
                maxAverage=propose
                pos=i+1
        return pos

    def maxAverageSearchAndOutput(self):
        k=v.positive_num_less_than_n("Enter 0<k<n:", self.length())
        number=self.findPos(k)
        print("Position is",number)
        print(self.average(k,number), end=" ")
        print("is the biggest average of  k list members standing in a row")
