from marshmallow import validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

from app.categories.constants import (
    NAME_MIN_LENGTH,
    NAME_MAX_LENGTH,
    NOTE_MAX_LENGTH,
)
from app.categories.models import Category
from app.extensions import db


class CategorySchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Category
        sqla_session = db.session
        load_instance = True

    name = auto_field(
        validate=validate.Length(min=NAME_MIN_LENGTH, max=NAME_MAX_LENGTH)
    )
    note = auto_field(validate=validate.Length(max=NOTE_MAX_LENGTH))
