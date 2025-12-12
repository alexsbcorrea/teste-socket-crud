from flask import Flask
from config import Config
from .extensions import db, socketio
from .routes.user_routes import user_bp
from .sockets import register_handlers

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    socketio.init_app(app)

    app.register_blueprint(user_bp, url_prefix='/users')

    register_handlers(socketio)

    return app, socketio
