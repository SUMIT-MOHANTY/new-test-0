# app/main.py
"""
Main application module that contains the Flask app instance.
"""
from flask import Flask
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create Flask application
app = Flask(__name__)

# Configure app
app.config.from_object('config.Config')

# Import routes to register them with the app
try:
    from app import routes
    logger.info("Routes imported successfully")
except ImportError as e:
    logger.warning(f"Routes import failed: {e}. This is expected if routes.py doesn't exist yet.")

@app.route('/health')
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}

if __name__ == '__main__':
    app.run(debug=True)
