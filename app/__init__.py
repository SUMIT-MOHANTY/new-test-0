import os
from flask import Flask
import logging
from database import db_session, init_db

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app(test_config=None):
    """Create and configure the Flask application."""
    try:
        # Create Flask app
        app = Flask(__name__, instance_relative_config=True)

        # Default configuration
        app.config.from_mapping(
            SECRET_KEY=os.environ.get('SECRET_KEY', 'dev'),
            DATABASE_URL=os.environ.get('DATABASE_URL', 'sqlite:///./test.db'),
        )

        # Override config with test config if provided
        if test_config:
            app.config.update(test_config)
            logger.info("App configured with test configuration")

        # Ensure the instance folder exists
        os.makedirs(app.instance_path, exist_ok=True)
        logger.info(f"Ensuring instance path exists: {app.instance_path}")

        # Initialize database
        init_db()

        # Register teardown to close db session
        @app.teardown_appcontext
        def shutdown_session(exception=None):
            db_session.remove()

        # Register routes
        from app.routes import register_routes
        register_routes(app)

        logger.info("Flask app created successfully")
        return app

    except Exception as e:
        logger.error(f"Error creating app: {e}")
        raise

# Create a development app instance if this file is run directly
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
