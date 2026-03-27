from flask import request, jsonify
import logging

# Configure logging
logger = logging.getLogger(__name__)

def register_routes(app):
    """Register all routes with the Flask app."""

    @app.route('/')
    def home():
        """Home route."""
        logger.info("Home route accessed")
        return jsonify({"status": "success", "message": "API is running"})

    @app.route('/api/health')
    def health_check():
        """Health check endpoint."""
        logger.info("Health check endpoint accessed")
        return jsonify({"status": "healthy"})

    @app.errorhandler(404)
    def not_found(e):
        """Handle 404 errors."""
        logger.warning(f"Route not found: {request.path}")
        return jsonify({"status": "error", "message": "Route not found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        """Handle 500 errors."""
        logger.error(f"Server error: {str(e)}")
        return jsonify({"status": "error", "message": "Internal server error"}), 500

    logger.info("Routes registered successfully")
