from marshmallow import EXCLUDE, Schema, fields, validate


class AccountCreateSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=64),
    )
    number = fields.String(
        allow_none=True,
        load_default=None,
        validate=validate.Length(max=256),
    )
    note = fields.String(
        allow_none=True,
        load_default=None,
        validate=validate.Length(max=256),
    )


class AccountSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String()
    number = fields.String()
    note = fields.String()
