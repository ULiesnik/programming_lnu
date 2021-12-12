from flask import request, jsonify
from sqlalchemy import desc
import transaction as t
import validation as v

from application import app, db


@app.route('/transaction', methods=['POST'])
def add():
    _data = request.json
    _errors = {}
    if v.checking(_data, v.types, v.conditions, _errors):
        new_t = t.Transaction(_data)
        db.session.add(new_t)
        db.session.commit()
        return jsonify({"message": "Transaction was successfully added"})
    else:
        return jsonify({"errors": _errors}), 400


@app.route('/transaction/<_name>', methods=['PUT'])
def update(_name):
    transaction = t.Transaction.query.get(_name)
    if transaction:
        _data = request.json
        _errors = {}
        if v.checking(_data, v.types, v.conditions, _errors):
            for key in _data:
                transaction.__dict__[key] = _data[key]
            db.session.commit()
            return jsonify({"message": "Transaction was successfully updated"})
        else:
            return jsonify({"errors": _errors}), 400
    else:
        return jsonify({"message": "Not found"}), 404


@app.route('/transaction/<_name>', methods=['DELETE'])
def delete(_name):
    transaction = t.Transaction.query.get(_name)
    if transaction:
        db.session.delete(transaction)
        db.session.commit()
        return jsonify({"message": "Transaction was successfully deleted"})
    else:
        return jsonify({"message": "Not found"}), 404


@app.route('/transaction/<_name>', methods=['GET'])
def get_transaction(_name):
    all_t = t.Transaction.query.get(_name)
    result = t.schema.dump(all_t)
    if result:
        return jsonify(result)
    else:
        return jsonify({"message": "Not found"}), 404


@app.route('/transactions', methods=['GET'])
def get_transactions():
    field = request.args.get('sort_by')
    sort_type = request.args.get('sort_type')
    val = request.args.get('s')
    offset = request.args.get('offset', 0)
    limit = request.args.get('limit')
    if val:
        q = t.Transaction.query.filter(t.Transaction.id == val)
    else:
        q = t.Transaction.query
    if field:
        if sort_type == "desc":
            q = q.order_by(desc(t.Transaction.__dict__[field]))
        else:
            q = q.order_by(t.Transaction.__dict__[field])
    total_count = q.count()
    if limit:
        q = q.offset(offset).limit(limit)
    transactions = q.all()
    result = t.schemas.dump(transactions)
    if result:
        return jsonify(result, {"count": total_count})
    else:
        return jsonify({"message": "Not found"}), 404


def run_it():
    app.run()
