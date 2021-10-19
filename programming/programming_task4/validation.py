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
        name=input_metod("Name:")
        while not name_conditions_fulfilled(name):
            print("This is invalid value for name. Try again, please")
            name=input_metod("Name:")
        return name
    return setter

def id_set(input_metod):
    def setter():
        id=input_metod("ID (10 numerical symbols without white spaces):")
        while not id_conditions_fulfilled(id):
            print("This value is invalid for id. Try again, please")
            id=input_metod("ID (10 numerical symbols without white spaces):")
        return id
    return setter

def card_set(input_metod):
    def setter():
        card=input_metod("Card number (16 numerical symbols without white spaces):")
        while not card_conditions_fulfilled(card):
            print("This value is invalid for card number. Try again, please")
            card=input_metod("Card number (16 numerical symbols without white spaces):")
        return card
    return setter

def cvc_set(input_metod):
    def setter():
        cvc=input_metod("CVC number of 3 or 4 numerical symbols:")
        while not cvc_conditions_fulfilled(cvc):
            print("This is invalid value for cvc. Try again, please")
            cvc=input_metod("CVC number of 3 or 4 numerical symbols:")
        return cvc
    return setter

def month_set(input_metod):
    def setter():
        m=input_metod("Month until valid:")
        while not month_conditions_fulfilled(m):
            print("This value is invalid for month. Try again, please")
            m=input_metod("Month until valid:")
        return m
    return setter

def year_set(input_metod):
    def setter():
        y=input_metod("Year until valid:")
        while not year_conditions_fulfilled(y):
            print("This value is invalid for year. Try again, please")
            y=input_metod("Year until valid:")
        return y
    return setter

def amount_set(input_metod):
    def setter():
        amount=input_metod("Amount:")
        while not amount_conditions_fulfilled(amount):
            print("This value is invalid for amount. Try again, please")
            amount=input_metod("Amount:")
        return amount
    return setter

def date_set(input_method):
    def setter():
        y=input_method("Year:")
        m=input_method("Month:")
        d=input_method("Day:")
        while not year_conditions_fulfilled(y) and not month_conditions_fulfilled(m) and not day_conditions_fulfilled(d):
            print("This values are invalid for date. Try again, please")
            y=input_method("Year:")
            m=input_method("Month:")
            d=input_method("Day:")
        return date(y,m,d)
    return setter

setters={
    "payer_name":name_set,
    "id":id_set,
    "card_number":card_set,
    "cvc":cvc_set,
    "date":date_set,
    "month":month_set,
    "year":year_set,
    "amount":amount_set
    }

#functions with decorators for reading from file
def file_name_input(input_metod):
    def setter():
        file=input_metod("Enter file name:")
        while not might_be_opened(file):
            print("Try again, please")
            file=input_metod("File name:")
        return file
    return setter

def data_checking(check):
    def conditions_checking(data,types,conditions):
        if check(data,types):
            for key in data:
                if conditions[key](data[key])==False:
                    print(key,"is invalid!")
                    return False
            return True
    return conditions_checking
                

def type_checking(data,types):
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


