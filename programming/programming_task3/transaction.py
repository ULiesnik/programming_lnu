import functions as f
import validation as v
from datetime import date
import json

class Transaction:
    
    def print(self):
        print("The transaction is made by ",self.payer_name)
        print("(ID -",self.id)
        print("card number -",self.card_number)
        print("CVC -",self.cvc)
        print("valid until -",self.month,".",self.year,")")
        print("Date is ",self.date)
        print("Amount is ", self.amount,'\n')

    def input(self):
        self.payer_name=v.data_input("Name:",v.name_conditions_fulfilled,v.str_input)
        self.id=v.data_input("ID (10 numerical symbols without white spaces):",v.id_conditions_fulfilled,v.str_input)
        self.card_number=v.data_input("Card number (16 numerical symbols without white spaces):",v.card_conditions_fulfilled,v.str_input)
        self.month=v.data_input("Month until valid:",v.month_conditions_fulfilled,v.num_input)
        self.year=v.data_input("Year until valid:",v.year_conditions_fulfilled,v.num_input)
        self.cvc=v.data_input("CVC number of 3 or 4 numerical symbols:",v.cvc_conditions_fulfilled,v.str_input)
        self.date=v.date_input()
        self.amount=v.data_input("Amount:",v.amount_conditions_fulfilled,v.num_input)

    def data_read(self, data):
        if v.data_type_check(data):
            if v.data_check(data,v.conditions):
                self.payer_name=data["Name"]
                self.id=data["ID"]
                self.card_number=data["Card"]
                self.month=data["Month"]
                self.year=data["Year"]
                self.cvc=data["CVC"]
                self.date=date(data["yyyy"],data["mm"],data["dd"])
                self.amount=data["Amount"]
                return True
            else:
                return False
        else:
            return False

    def data_as_str_line(self):
        line='{"Name":"'+self.payer_name+'","ID":"'+self.id+'","Card":"'+self.card_number
        line+='","CVC":"'+self.cvc+'","Month":"'+str(self.month)+'","Year":"'+str(self.year)
        line+='","yyyy":"'+str(self.date.year)+'","mm":"'+str(self.date.month)+'","dd":"'+str(self.date.day)
        line+='","Amount":"'+str(self.amount)+'"}'
        return line
