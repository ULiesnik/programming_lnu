from flask import request, jsonify
from sqlalchemy import desc
import transaction as t
import validation as v
import user
from application import app, db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
import datetime


@jwt_required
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


@jwt_required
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


@jwt_required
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


@app.route("/auth/signup", methods=["POST"])
def signup():
    _data = request.json
    _errors = {}
    if v.checking(_data, v.u_types, v.u_conditions, _errors):
        _user = user.User(_data)
        _user.hash_password()
        db.session.add(_user)
        db.session.commit()
        return jsonify({"message": "User was successfully added"})
    else:
        return jsonify({"errors": _errors}), 400


@app.route("/auth/login", methods=["POST"])
def login():
    _data = request.json
    _user = user.User.query.get(_data["email"])
    if _user:
        authorized = _user.chedk_password(_data["password"])
        if authorized:
            expires = datetime.timedelta(hours=1)
            access_token = create_access_token(identity=_user.id, expires_delta=expires)
            return jsonify({"message": "You logged in successfully", "token": access_token})
    return jsonify({"message": "Either email or password are invalid"}), 400


def run_it():
    app.run()
