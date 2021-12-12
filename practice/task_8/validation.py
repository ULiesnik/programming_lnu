import datetime
from datetime import date, datetime


def data_checking(check):
    def conditions_checking(_data, _types, _conditions, _errors):
        if check(_data, _types, _errors):
            for key in _data:
                if not _conditions[key](_data[key]):
                    _errors.update({key: "not valid for this field"})
                    return False
            return True

    return conditions_checking


@data_checking
def checking(_data, _types, _errors):
    for key in _data:
        try:
            if key != "date":
                _data[key] = _types[key](_data[key])
            else:
                _data[key] = datetime.strptime(_data[key], "%d-%m-%Y")
        except ValueError:
            _errors.update({key: "not valid data type"})
            return False
    return True


# validation conditions for each field
def name_conditions_fulfilled(name):
    if 40 > len(name) > 2 and name.isalpha() and name.istitle():
        return True
    return False


def id_conditions_fulfilled(id):
    if len(id) == 10 and id.isdigit():
        return True
    return False


def card_conditions_fulfilled(num):
    if len(num) == 16 and num.isdigit():
        return True
    return False


def cvc_conditions_fulfilled(num):
    if 2 < len(num) < 5 and num.isdigit():
        return True
    return False


def month_conditions_fulfilled(m):
    if 0 < m < 13:
        return True
    return False


def year_conditions_fulfilled(y):
    if 1990 < y < 2100:
        return True
    return False


def date_conditions_fulfilled(d):
    if d.month in days_in_month.keys() and 0 < d.day <= days_in_month[d.month] and 1990 < d.year < 2100:
        return True
    return False


def amount_conditions_fulfilled(a):
    if a > 0:
        return True
    return False


def email_conditions_fulfilled(email):
    email.lower()
    if email.endswith("@gmail.com") or email.endswith("@i.ua") or email.endswith("@ukr.net"):
        if not email.isspace():
            return True
    return False


def password_conditions_fulfilled(pw):
    if not pw.islower() and not pw.isdigit():
        return True
    return False


conditions = {
    "payer_name": name_conditions_fulfilled,
    "id": id_conditions_fulfilled,
    "card_number": card_conditions_fulfilled,
    "cvc": cvc_conditions_fulfilled,
    "month": month_conditions_fulfilled,
    "year": year_conditions_fulfilled,
    "date": date_conditions_fulfilled,
    "amount": amount_conditions_fulfilled
}

types = {
    "payer_name": str,
    "id": str,
    "cvc": str,
    "card_number": str,
    "month": int,
    "year": int,
    "date": date,
    "amount": float
}

days_in_month = {
    1: 31,
    2: 29,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}

u_conditions = {
    "id": id_conditions_fulfilled,
    "first_name": name_conditions_fulfilled,
    "last_name": name_conditions_fulfilled,
    "email": email_conditions_fulfilled,
    "password": password_conditions_fulfilled
}
u_types = {
    "id": str,
    "first_name": str,
    "last_name": str,
    "email": str,
    "password": str
}


