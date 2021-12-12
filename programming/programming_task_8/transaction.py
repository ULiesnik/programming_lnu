import validation as v
import datetime
from flask import Flask, request, jsonify
from marshmallow import Schema, fields
from application import db


class Transaction(db.Model):
    payer_name = db.Column(db.String(50), primary_key=True)
    id = db.Column(db.String(10), unique=True)
    card_number = db.Column(db.String(16), unique=True)
    cvc = db.Column(db.String(4))
    month = db.Column(db.Integer)
    year = db.Column(db.Integer)
    date = db.Column(db.Date)
    amount = db.Column(db.Integer)

    def __init__(self, data):
        for key in data:
            self.__dict__[key] = data[key]

    def __repr__(self):
        line = self.payer_name + ' ' + self.id + '' + self.card_number
        line += ' ' + self.cvc + ' ' + str(self.month) + ' ' + str(self.year)
        line += ' ' + datetime.date.strftime(self.date, "%d-%m-%Y") + ' ' + str(self.amount)
        return line


class TransactionSchema(Schema):
    class Meta:
        fields = ("payer_name", "id", "cvc", "card_number", "month", "year", "date", "amount")


schema = TransactionSchema()
schemas = TransactionSchema(many=True)


