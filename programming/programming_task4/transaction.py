import functions as f
import validation as v
from datetime import date
import json

class Transaction:
    
    def print(self):
        for key in self.__dict__:
            print(key,":",self.__dict__[key])
        print('\n')
        
    def input(self):
        for key in v.setters:
            self.__dict__[key]=v.setters[key](v.value_set(v.types[key]))()

    def data_read(self,data):
        if v.data_checking(v.type_checking)(data,v.types,v.conditions):
            for key in data:
                if key!="dd" and key!="mm" and key!="yyyy":
                    self.__dict__[key]=data[key]
                else:
                    self.date=date(data["yyyy"],data["mm"],data["dd"])
            return True
        else:
            return False

    def data_as_str_line(self):
        line='{"payer_name":"'+self.payer_name+'","id":"'+self.id+'","card_number":"'+self.card_number
        line+='","cvc":"'+self.cvc+'","month":"'+str(self.month)+'","year":"'+str(self.year)
        line+='","yyyy":"'+str(self.date.year)+'","mm":"'+str(self.date.month)+'","dd":"'+str(self.date.day)
        line+='","amount":"'+str(self.amount)+'"}'
        return line
