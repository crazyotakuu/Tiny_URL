import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class BaseConfig:
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'app.db')}"
    SQL_TRACK_MODIFICATION= False

    CACHE_TYPE="SimpleCache"
    CACHE_DEFAULT_TIMEOUT=300