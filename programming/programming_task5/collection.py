import transaction as t
import validation as v
import json
from datetime import date
class Collection:
    def __init__(self):
        self.array=[]

    def new_member_input(self):
        T=t.Transaction()
        T.input()
        self.array.append(T)

    def add_member_to_file(self,file):
        self.new_member_input()
        self.write_to_file(file)

    def remove_member(self,value):
        found,pos=self.is_found(value)
        if found:
            T=self.array[pos]
            self.array.remove(T)
            return True
        return False

    def remove_from_file(self,file,value):
        if self.remove_member(value):
            self.write_to_file(file)

    def edit(self,value):
        if self.remove_member(value):
            self.new_member_input()

    def edit_in_file(self,file,value):
        self.edit(value)
        self.write_to_file(file)

    def write_to_file(self,file):
        with open(file,"w") as F:
            for T in self.array:
                line=T.data_as_str_line()+'\n'  
                F.write(line)

    def read_from_file(self,file):
        with open(file,"r") as F:
            for line in F:
                d=json.loads(line)
                T=t.Transaction()
                if T.data_read(d):
                    self.array.append(T)

    def is_found(self,value):
        for i in range(len(self.array)):
            T=self.array[i]
            if value in str(T.__dict__.values()):
                return True, i
        print("Value is not found")
        return False, -1

    def search(self,value):
        found,pos=self.is_found(value)
        if found:
            print("Value is found:")
            self.array[pos].print()

    def sort(self,field):
        for i in range(len(self.array)):
            for j in range(len(self.array)):
                if self.array[i].__dict__[field]<self.array[j].__dict__[field]:
                    temp=self.array[i]
                    self.array[i]=self.array[j]
                    self.array[j]=temp

    def print(self):
        print("Transactions are:")
        for i in range(len(self.array)):
            print("Transaction",i)
            self.array[i].print()

    def copy(self):
        new_collection=Collection()
        for transaction in self.array:
            new_collection.array.append(transaction)
        return new_collection

    def names_as_str(self):
        line="- "
        for member in self.array:
            line+=member.__dict__["payer_name"]+" - "
        return line
