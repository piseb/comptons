from flask import Blueprint, Flask

from app.config import Config
from app.extensions import db, migrate
from app.errors import register_error_handlers
from app.accounts.routes import bp as accounts
from app.categories.routes import bp as categories


def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    migrate.init_app(app, db)
    register_error_handlers(app)

    api = Blueprint("api", __name__, url_prefix="/api")
    api.register_blueprint(accounts)
    api.register_blueprint(categories)
    app.register_blueprint(api)

    return app
