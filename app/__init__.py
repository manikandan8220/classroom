from flask import Flask
from .config import Config
from .extensions import db, socketio

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # INIT EXTENSIONS
    db.init_app(app)
    socketio.init_app(app)

    # IMPORT BLUEPRINTS
    from .routes.main_routes import main_bp
    from .routes.auth_routes import auth_bp
    from .routes.course_routes import course_bp
    from .routes.classroom_routes import classroom_bp

    # REGISTER BLUEPRINTS
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(course_bp)
    app.register_blueprint(classroom_bp)

    with app.app_context():
        db.create_all()

    return app



