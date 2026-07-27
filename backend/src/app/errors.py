from flask import jsonify
from werkzeug.exceptions import HTTPException
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from app.extensions import db


def register_error_handlers(app):
    @app.errorhandler(ValidationError)
    def handle_validation_error(err):
        return jsonify(errors=err.messages), 400

    @app.errorhandler(IntegrityError)
    def handle_integrity_error(err):
        db.session.rollback()
        return jsonify(error="resource already exists or violates a constraint"), 409

    @app.errorhandler(HTTPException)
    def handle_http_exception(err):
        return jsonify(error=err.description), err.code
