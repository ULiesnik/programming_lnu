import validation as v
from datetime import date, time

class VactinationPointRequest:

    def print(self):
        for key in self.__dict__:
            print(key,":",self.__dict__[key], end=" - ")
        print('\n')
        
    def input(self):
        for key in v.setters:
            self.__dict__[key]=v.setters[key]()

    def data_read(self,data):
        if v.checking(data,v.types,v.conditions):
            for key in data:
                if key!="dd" and key!="mm" and key!="yyyy" and key!="hour" and key!="minute":
                    self.__dict__[key]=data[key]
                else:
                    self.date=date(data["yyyy"],data["mm"],data["dd"])
                    self.time=time(data["hour"],data["minute"])
            return True
        else:
            return False

    def data_as_str_line(self):
        line='{"name":"'+self.name+'","id":"'+self.id+'","point":"'+self.point
        line+='","yyyy":"'+str(self.date.year)+'","mm":"'+str(self.date.month)+'","dd":"'+str(self.date.day)
        line+='","hour":"'+str(self.time.hour)+'","minute":"'+str(self.time.minute)+'"}'
        return line