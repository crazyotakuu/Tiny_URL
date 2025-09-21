from url_api import url_bp

def register_blueprints(app):
    app.register_blueprint(url_bp)