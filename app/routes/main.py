from flask import Blueprint, render_template, request, jsonify, current_app
import os
from app.utils.validators import allowed_file
from app.utils.color_extractor import extract_colors

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@main_bp.route('/extract', methods=['POST'])
def extract():
    """Extract colors from uploaded image"""
    try:
        # Validate file upload
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP, WEBP'}), 400
        
        # Get number of colors
        try:
            num_colors = int(request.form.get('num_colors', 5))
            if num_colors < 1 or num_colors > 20:
                return jsonify({'error': 'Number of colors must be between 1 and 20'}), 400
        except ValueError:
            return jsonify({'error': 'Invalid number of colors'}), 400
        
        # Save uploaded file temporarily
        temp_path = os.path.join(current_app.config['UPLOAD_FOLDER'], 'temp_image.png')
        file.save(temp_path)
        
        # Extract colors
        colors = extract_colors(temp_path, num_colors)
        
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        return jsonify({'colors': colors})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500