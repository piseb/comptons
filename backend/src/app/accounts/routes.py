from flask import Blueprint, abort, jsonify, request

from app.extensions import db
from app.accounts.schemas import AccountSchema
from app.accounts.models import Account

bp = Blueprint("accounts", __name__, url_prefix="/accounts")


@bp.post("")
def create():
    schema = AccountSchema()
    account = schema.load(request.get_json())
    db.session.add(account)
    db.session.commit()
    return jsonify(schema.dump(account)), 201


@bp.get("")
def all():
    accounts = db.session.scalars(db.select(Account)).all()
    accounts_schema = AccountSchema(many=True)
    return jsonify(accounts_schema.dump(accounts)), 200


@bp.post("/search")
def search():
    rd = request.get_json()
    name = rd.get("name", None)
    if not name:
        abort(400, "query parameter 'name' is required")
    account = db.session.scalar(db.select(Account).filter_by(name=name))
    if account is None:
        abort(404, "Account not found")
    return jsonify(AccountSchema().dump(account)), 200
