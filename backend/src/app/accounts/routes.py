from flask import Blueprint, jsonify

from app.extensions import db
from app.accounts.schemas import AccountSchema
from app.accounts.models import Account

bp = Blueprint("accounts", __name__, url_prefix="/accounts")


@bp.get("")
def all():
    accounts = db.session.scalars(db.select(Account)).all()
    accounts_schema = AccountSchema(many=True)
    return jsonify(accounts_schema.dump(accounts)), 200
