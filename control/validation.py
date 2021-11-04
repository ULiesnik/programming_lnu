from datetime import date, time
def value_set(type=str):
    def setter(condition_text):
        isValid=0
        while isValid==0:
            try:
                print(condition_text)
                data=type(input())
                isValid=1
            except ValueError:
                print("This is not valid! Try again please:")
        return data
    return setter

def name_set(input_metod):
    def setter():
        name=input_metod()
        while not name_conditions_fulfilled(name):
            print("This is invalid value for name. Try again, please")
            name=input_metod()
        return name
    return setter

@name_set
def name_setter():
    return value_set()("Name:")

def id_set(input_metod):
    def setter():
        id=input_metod()
        while not id_conditions_fulfilled(id):
            print("This value is invalid for id. Try again, please")
            id=input_metod()
        return id
    return setter

@id_set
def id_setter():
    return value_set()("ID (5 numerical symbols without white spaces):")

def point_set(input_metod):
    def setter():
        print("Available points are:",points)
        point=input_metod()
        while not point_conditions_fulfilled(point):
            print("This value is invalid for point. Try again, please - use one of options above")
            point=input_metod()
        return point
    return setter

@point_set
def point_setter():
    return value_set()("Point:")


def date_set(input_method):
    def setter():
        y,m,d=input_method()
        while not year_conditions_fulfilled(y) or not month_conditions_fulfilled(m) or not days_conditions_fulfilled(d,m):
            print("This values are invalid for date. Try again, please")
            y,m,d=input_method()
        return date(y,m,d)
    return setter

@date_set
def date_setter():
    y=value_set(int)("Year:")
    m=value_set(int)("Month:")
    d=value_set(int)("Day:")
    return y,m,d

def time_set(input_method):
    def setter():
        h,m=input_method()
        while not hour_conditions_fulfilled(h) and minute_conditions_fulfilled(m):
            print("This values are invalid for time. Try again, please")
            h,m=input_method()
        return time(h,m)
    return setter

@time_set
def time_setter():
    h=value_set(int)("Hour (10-17):")
    m=value_set(int)("Minute (0, 20 or 40):")
    return h,m

setters={
    "name":name_setter,
    "id":id_setter,
    "point":point_setter,
    "date":date_setter,
    "time":time_setter
    }

types={
    "name":str,
    "id":str,
    "point":str,
    "dd":int,
    "mm":int,
    "yyyy":int,
    "date":int,
    "hour":int,
    "minute":int,
    "time":int
    }

days_in_month={
    1 or 3 or 5 or 7 or 8 or 10 or 12 : 31,
    4 or 6 or 9 or 11 : 30,
    2 : 29
    }

def days_conditions_fulfilled(d,m):
    if d>0 and d<=days_in_month[m]:
        return True
    return False

def day_conditions_fulfilled(d):
    if d>0 and d<32:
        return True
    return False

def month_conditions_fulfilled(m):
    if m>0 and m<13:
        return True
    return False

def year_conditions_fulfilled(y):
    if y>2019 and y<2023:
        return True
    return False

def name_conditions_fulfilled(name):
    if len(name)<40 and len(name)>2 and name.isalpha() and name.istitle():
        return True
    return False

def id_conditions_fulfilled(id):
    if len(id)==5 and id.isdigit():
        return True
    return False

def point_conditions_fulfilled(point):
    if point in points:
        return True
    return False

points=["Forum","Spartak","LNU","Scrynja"]

def hour_conditions_fulfilled(h):
    if h>9 and h<18:
        return True
    return False

def minute_conditions_fulfilled(m):
    if m==0 or m==20 or m==40:
        return True
    return False

conditions={
    "name":name_conditions_fulfilled,
    "id":id_conditions_fulfilled,
    "point":point_conditions_fulfilled,
    "dd":day_conditions_fulfilled,
    "mm":month_conditions_fulfilled,
    "yyyy":year_conditions_fulfilled,
    "hour":hour_conditions_fulfilled,
    "minute":minute_conditions_fulfilled
    }

def data_checking(check):
    def conditions_checking(data,types,conditions):
        if check(data,types):
            for key in data:
                if conditions[key](data[key])==False:
                    print(key,"is not valid!")
                    return False
            return True
    return conditions_checking
                
@data_checking
def checking(data,types):
    for key in data:
        try:
            data[key]=types[key](data[key])
        except ValueError:
            print(data[key],"has invalid type for",key)
            return False
    return True
