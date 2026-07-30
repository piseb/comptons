from flask import Blueprint, abort, jsonify, request
from flask.typing import ResponseReturnValue

from app.extensions import db
from app.accounts.schemas import AccountSchema
from app.accounts.models import Account

bp = Blueprint("accounts", __name__, url_prefix="/accounts")


@bp.post("")
def create() -> ResponseReturnValue:
    schema = AccountSchema()
    account = schema.load(request.get_json())
    db.session.add(account)
    db.session.commit()
    return jsonify(schema.dump(account)), 201


@bp.delete("/<int:account_id>")
def delete_account(account_id: int) -> ResponseReturnValue:
    account = db.session.get(Account, account_id)
    if account is None:
        abort(404, "Account not found")
    db.session.delete(account)
    db.session.commit()
    return "", 204


@bp.get("")
def all() -> ResponseReturnValue:
    accounts = db.session.scalars(db.select(Account)).all()
    accounts_schema = AccountSchema(many=True)
    return jsonify(accounts_schema.dump(accounts)), 200


@bp.post("/search")
def search() -> ResponseReturnValue:
    rd = request.get_json()
    name = rd.get("name", None)
    if not name:
        abort(400, "field name 'name' is required")
    account = db.session.scalar(db.select(Account).filter_by(name=name))
    if account is None:
        abort(404, "Account not found")
    return jsonify(AccountSchema().dump(account)), 200
