def chackIfLess(a,b):
    if(b<a):
        return b,a   
    else:
        return a,b
    
def positive_num_input(condition_text):
    n=-1
    while n<=0:
        n=num_input(condition_text)    
    return n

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

def positive_num_less_than_n(condition_text, n):
    num=-1
    while n<num or num<0:
        num=num_input(condition_text)    
    return num

def choice_input(options):
    choice=input()
    is_valid = choice in options
    while is_valid==False:
        print("The symbol is inwalid! \n Enter one of the symbols suggested above:")
        choice=input()
        is_valid = choice in options
    return choice
