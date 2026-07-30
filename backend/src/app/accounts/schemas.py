from marshmallow import validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

from app.accounts.constants import (
    NAME_MAX_LENGTH,
    NAME_MIN_LENGTH,
    NUMBER_MAX_LENGTH,
    NUMBER_MIN_LENGTH,
    NOTE_MAX_LENGTH,
)
from app.accounts.models import Account
from app.extensions import db


class AccountSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Account
        sqla_session = db.session
        load_instance = True

    name = auto_field(
        validate=validate.Length(min=NAME_MIN_LENGTH, max=NAME_MAX_LENGTH)
    )
    number = auto_field(
        validate=validate.Length(min=NUMBER_MIN_LENGTH, max=NUMBER_MAX_LENGTH)
    )
    note = auto_field(validate=validate.Length(max=NOTE_MAX_LENGTH))
