from .database import db, migrate
from .cache import cache

def init_extensions(app):
    db.init_app(app)
    migrate.init_app(app)
    cache.init_app(app)

    