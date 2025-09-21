from flask import Flask
from .config import BaseConfig
from .extensions import init_extensions

def create_app():
    app = Flask(__name__)
    app.config.from_object(BaseConfig)

    init_extensions(app)

    from .routes import register_blueprints
    register_blueprints(app)

    with app.app_context():
        db.create_all()

    return app
