class LinkedListIterator:
    def __init__(self,head):
        self.current=head
        self.counter=0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current:
            element=self.current
            self.current=self.current.next
            self.counter+=1
            return element
        else:
            raise StopIteration

    