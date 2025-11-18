from flask import Blueprint, render_template, jsonify
from app.database.db import get_all_palettes, delete_palette_from_db

gallery_bp = Blueprint('gallery', __name__)

@gallery_bp.route('/gallery')
def gallery():
    """Display saved palettes"""
    return render_template('gallery.html')

@gallery_bp.route('/get-palettes')
def get_palettes():
    """Retrieve all saved palettes"""
    try:
        palettes = get_all_palettes()
        return jsonify({'palettes': palettes})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@gallery_bp.route('/delete-palette/<int:palette_id>', methods=['DELETE'])
def delete_palette(palette_id):
    """Delete a palette from the database"""
    try:
        delete_palette_from_db(palette_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500