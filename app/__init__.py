from flask import Flask

def create_app():
    app = Flask(__name__)

    # Register blueprints
    from app.routes import calculator_bp
    from app.api.advanced_routes import advanced_bp

    app.register_blueprint(calculator_bp)
    app.register_blueprint(advanced_bp)

    return app
