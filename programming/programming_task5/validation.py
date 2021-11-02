from datetime import date
#functions with decorators for reading from the console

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
    return value_set()("ID (10 numerical symbols without white spaces):")

def card_set(input_metod):
    def setter():
        card=input_metod()
        while not card_conditions_fulfilled(card):
            print("This value is invalid for card number. Try again, please")
            card=input_metod()
        return card
    return setter

@card_set
def card_setter():
    return value_set()("Card number (16 numerical symbols without white spaces):")

def cvc_set(input_metod):
    def setter():
        cvc=input_metod()
        while not cvc_conditions_fulfilled(cvc):
            print("This is invalid value for cvc. Try again, please")
            cvc=input_metod()
        return cvc
    return setter

@cvc_set
def cvc_setter():
    return value_set()("CVC number of 3 or 4 numerical symbols:")

def month_set(input_metod):
    def setter():
        m=input_metod()
        while not month_conditions_fulfilled(m):
            print("This value is invalid for month. Try again, please")
            m=input_metod()
        return m
    return setter

@month_set
def month_setter():
    return value_set(int)("Month until valid:")

def year_set(input_metod):
    def setter():
        y=input_metod()
        while not year_conditions_fulfilled(y):
            print("This value is invalid for year. Try again, please")
            y=input_metod()
        return y
    return setter

@year_set
def year_setter():
    return value_set(int)("Year until valid:")

def amount_set(input_metod):
    def setter():
        amount=input_metod()
        while not amount_conditions_fulfilled(amount):
            print("This value is invalid for amount. Try again, please")
            amount=input_metod()
        return amount
    return setter

@amount_set
def amount_setter():
    return value_set(int)("Amount:")

def date_set(input_method):
    def setter():
        y,m,d=input_method()
        while not year_conditions_fulfilled(y) or not month_conditions_fulfilled(m) or not day_conditions_fulfilled(d):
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

setters={
    "payer_name":name_setter,
    "id":id_setter,
    "card_number":card_setter,
    "cvc":cvc_setter,
    "date":date_setter,
    "month":month_setter,
    "year":year_setter,
    "amount":amount_setter
    }

#functions with decorators for reading from file
def file_name_set(input_metod):
    def setter():
        file=input_metod()
        while not might_be_opened(file):
            print("Try again, please")
            file=input_metod()
        return file
    return setter

@file_name_set
def file_name_input():
    return value_set()("Enter file name:")

def data_checking(check):
    def conditions_checking(data,types,conditions):
        if check(data,types):
            for key in data:
                if conditions[key](data[key])==False:
                    print(key,"is invalid!")
                    return False
            return True
    return conditions_checking
                
@data_checking
def checking(data,types):
    for key in data:
        try:
            data[key]=types[key](data[key])
        except ValueError:
            print(data[key],"is not valid for",key)
            return False
    return True

def might_be_opened(file):
    try:
        open(file)
        return True
    except FileNotFoundError:
        print("Can not find and open file!")
        return False

#validation conditions for each field
def name_conditions_fulfilled(name):
    if len(name)<40 and len(name)>2 and name.isalpha() and name.istitle():
        return True
    return False

def id_conditions_fulfilled(id):
    if len(id)==10 and id.isdigit():
        return True
    return False

def card_conditions_fulfilled(num):
    if len(num)==16 and num.isdigit():
        return True
    return False

def cvc_conditions_fulfilled(num):
    if len(num)>2 and len(num)<5 and num.isdigit():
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
    if y>1990 and y<2100:
        return True
    return False

def amount_conditions_fulfilled(a):
    if a>0:
        return True
    return False

conditions={
    "payer_name":name_conditions_fulfilled,
    "id":id_conditions_fulfilled,
    "card_number":card_conditions_fulfilled,
    "cvc":cvc_conditions_fulfilled,
    "dd":day_conditions_fulfilled,
    "mm":month_conditions_fulfilled,
    "yyyy":year_conditions_fulfilled,
    "month":month_conditions_fulfilled,
    "year":year_conditions_fulfilled,
    "amount":amount_conditions_fulfilled
    }

types={
    "payer_name":str,
    "id":str,
    "card_number":str,
    "cvc":str,
    "dd":int,
    "mm":int,
    "yyyy":int,
    "date":int,
    "month":int,
    "year":int,
    "amount":int
    }

#for menu:
def choice_input(options):
    choice=input()
    is_valid = choice in options
    while is_valid==False:
        print("The symbol is inwalid! \n Enter one of the symbols suggested above:")
        choice=input()
        is_valid = choice in options
    return choice


