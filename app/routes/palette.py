from flask import Blueprint, request, jsonify, send_file
from io import BytesIO
from app.database.db import save_palette_to_db

palette_bp = Blueprint('palette', __name__)

@palette_bp.route('/save-palette', methods=['POST'])
def save_palette():
    """Save the palette and image to database"""
    try:
        data = request.get_json()
        colors = data.get('colors', [])
        image_data = data.get('imageData', '')
        filename = data.get('filename', 'unknown.png')
        
        if not colors or not image_data:
            return jsonify({'error': 'No colors or image data provided'}), 400
        
        # Remove the data URL prefix (e.g., "data:image/png;base64,")
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # Save to database
        palette_id = save_palette_to_db(image_data, colors, filename)
        
        return jsonify({'success': True, 'id': palette_id})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@palette_bp.route('/download-css', methods=['POST'])
def download_css():
    """Generate and download CSS file with color variables"""
    try:
        data = request.get_json()
        colors = data.get('colors', [])
        
        if not colors:
            return jsonify({'error': 'No colors provided'}), 400
        
        # Generate CSS content
        css_content = ":root {\n"
        for i, color in enumerate(colors, 1):
            hex_value = color.get('hex', '#000000')
            css_content += f"    --color-{i}: {hex_value};\n"
        css_content += "}\n"
        
        # Create BytesIO object
        css_file = BytesIO()
        css_file.write(css_content.encode('utf-8'))
        css_file.seek(0)
        
        return send_file(
            css_file,
            mimetype='text/css',
            as_attachment=True,
            download_name='color-palette.css'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500