from app.routes.main import main_bp
from app.routes.palette import palette_bp
from app.routes.gallery import gallery_bp

def register_blueprints(app):
    """Register all blueprints with the Flask app"""
    app.register_blueprint(main_bp)
    app.register_blueprint(palette_bp)
    app.register_blueprint(gallery_bp)