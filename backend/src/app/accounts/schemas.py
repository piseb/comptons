from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from app.accounts.models import Account
from app.extensions import db


class AccountSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Account
        sqla_session = db.session
        load_instance = True
