from datetime import date
#for writing from the console
def num_input(condition_text):
    is_valid=0
    while is_valid==0:
        try:
            print(condition_text)
            n=int(input())
            is_valid=1
        except ValueError:
            print("This is not valid! Try again please:")
    return n

def str_input(condition_text):
    print(condition_text)
    s=input()
    return s

def data_input(condition_text,condition,data_input_method):
    isValid=0
    while isValid==0:
        d=data_input_method(condition_text)
        if condition(d):
            isValid=1
        else:
            print("Data is not valid. Try again, please:")
    return d

def date_input():
    year=data_input("Year is:",year_conditions_fulfilled,num_input)
    month=data_input("Month is:",month_conditions_fulfilled,num_input)
    day=data_input("Day is:",day_conditions_fulfilled,num_input)
    return date(year,month,day)

#validation conditions for each field in class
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
#for reading from files:
def data_check(data,conditions):
    for key in data:
        if conditions[key](data[key])==False:
            print(key,"is invalid!")
            return False
    return True

def data_type_check(data):
    for key in data:
        if key=="dd" or key=="mm" or key=="yyyy" or key=="month" or key=="year" or key=="amount":
            try:
                data[key]=int(data[key])
            except ValueError:
                return False
    return True

def might_be_opened(file):
    try:
        open(file)
        return True
    except FileNotFoundError:
        print("Can not find and open file!")
        return False

def file_name_input():
    file=str_input("Enter file name:")
    while not might_be_opened(file):
        file=str_input("Can not find such file. Enter name once again:")
    return file
#for menu:
def choice_input(options):
    choice=input()
    is_valid = choice in options
    while is_valid==False:
        print("The symbol is inwalid! \n Enter one of the symbols suggested above:")
        choice=input()
        is_valid = choice in options
    return choice
