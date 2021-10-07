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
        self.payer_name=v.data_input("Name:",v.name_conditions_fulfilled,v.str_input)
        self.id=v.data_input("ID (10 numerical symbols without white spaces):",v.id_conditions_fulfilled,v.str_input)
        self.card_number=v.data_input("Card number (16 numerical symbols without white spaces):",v.card_conditions_fulfilled,v.str_input)
        self.month=v.data_input("Month until valid:",v.month_conditions_fulfilled,v.num_input)
        self.year=v.data_input("Year until valid:",v.year_conditions_fulfilled,v.num_input)
        self.cvc=v.data_input("CVC number of 3 or 4 numerical symbols:",v.cvc_conditions_fulfilled,v.str_input)
        self.date=v.date_input()
        self.amount=v.data_input("Amount:",v.amount_conditions_fulfilled,v.num_input)

    def data_read(self,data):
        if v.data_type_check(data):
            if v.data_check(data,v.conditions):
                for key in data:
                    if key!="dd" and key!="mm" and key!="yyyy":
                        self.__dict__[key]=data[key]
                    else:
                        self.date=date(data["yyyy"],data["mm"],data["dd"])
                return True
            else:
                return False
        else:
            return False

    def data_as_str_line(self):
        line='{"payer_name":"'+self.payer_name+'","id":"'+self.id+'","card_number":"'+self.card_number
        line+='","cvc":"'+self.cvc+'","month":"'+str(self.month)+'","year":"'+str(self.year)
        line+='","yyyy":"'+str(self.date.year)+'","mm":"'+str(self.date.month)+'","dd":"'+str(self.date.day)
        line+='","amount":"'+str(self.amount)+'"}'
        return line
