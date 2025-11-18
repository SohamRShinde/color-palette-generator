from flask import Flask
from config import Config
from app.database.db import init_db

def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize database
    with app.app_context():
        init_db()
    
    # Register blueprints
    from app.routes import register_blueprints
    register_blueprints(app)
    
    # Register error handlers
    @app.errorhandler(413)
    def too_large(e):
        from flask import jsonify
        return jsonify({'error': 'File is too large. Maximum size is 16MB'}), 413
    
    return app