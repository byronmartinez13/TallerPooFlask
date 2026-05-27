from flask import Flask
from app.routes import main
from app.blueprints.bloques.routes import bloques_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(main)
    app.register_blueprint(bloques_bp)
    return app
