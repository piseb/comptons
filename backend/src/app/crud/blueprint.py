from flask import Blueprint, abort, jsonify, request
from flask.typing import ResponseReturnValue
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from sqlalchemy import inspect as sa_inspect

from app.extensions import Base, db


def create_crud_blueprint(
    model: type[Base],
    schema: type[SQLAlchemyAutoSchema],
    url_prefix: str,
) -> Blueprint:
    blueprint_name = url_prefix.strip("/")
    not_found_message = f"{model.__name__} not found"
    bp = Blueprint(blueprint_name, __name__, url_prefix=url_prefix)

    dump_schema = schema()
    list_schema = schema(many=True)
    filterable_fields = {c.key for c in sa_inspect(model).mapper.column_attrs}

    def get_or_404(entity_id: int) -> Base:
        entity = db.session.get(model, entity_id)
        if entity is None:
            abort(404, not_found_message)
        return entity

    @bp.post("")
    def create() -> ResponseReturnValue:
        entity = dump_schema.load(request.get_json())
        db.session.add(entity)
        db.session.commit()
        return jsonify(dump_schema.dump(entity)), 201

    @bp.get("")
    def list_all() -> ResponseReturnValue:
        entities = db.session.scalars(db.select(model)).all()
        return jsonify(list_schema.dump(entities)), 200

    @bp.patch("/<int:entity_id>")
    def update(entity_id: int) -> ResponseReturnValue:
        entity = get_or_404(entity_id)
        data = schema(partial=True, load_instance=False).load(request.get_json())
        for field, value in data.items():
            setattr(entity, field, value)
        db.session.commit()
        return jsonify(dump_schema.dump(entity)), 200

    @bp.delete("/<int:entity_id>")
    def delete(entity_id: int) -> ResponseReturnValue:
        entity = get_or_404(entity_id)
        db.session.delete(entity)
        db.session.commit()
        return "", 204

    @bp.post("/search")
    def search() -> ResponseReturnValue:
        filters = request.get_json(silent=True) or {}
        if not filters:
            abort(400, "at least one filter is required")

        unknown = set(filters) - filterable_fields
        if unknown:
            abort(400, f"unknown filter field(s): {', '.join(sorted(unknown))}")

        query = db.select(model)
        for field, value in filters.items():
            column = getattr(model, field)
            query = query.where(
                column.in_(value) if isinstance(value, list) else column == value
            )

        entities = db.session.scalars(query).all()
        return jsonify(list_schema.dump(entities)), 200

    return bp
