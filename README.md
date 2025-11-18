# Image Color Palette Generator

A Flask web application that extracts the most dominant colors from uploaded images and displays them in a beautiful, interactive palette.

## Features

- **Image Upload**: Drag-and-drop or click to upload images (PNG, JPG, JPEG, GIF, BMP, WEBP)
- **Color Extraction**: Extract 1-20 most common colors from any image
- **Quick Select Buttons**: Instantly select Top 3, 5, 8, or 10 colors
- **Copy to Clipboard**: Copy HEX or RGB values with one click
- **Download CSS**: Export color palette as a CSS file with CSS variables
- **Responsive Design**: Beautiful Bootstrap 5 interface
- **Real-time Preview**: See uploaded image before processing

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project**

2. **Navigate to the project directory**
   ```bash
   cd color-palette-generator
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

5. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to**
   ```
   http://localhost:5000
   ```

3. **You should see the Image Color Palette Generator interface**

## Usage

1. **Upload an Image**
   - Click on the upload area or drag and drop an image file
   - Supported formats: PNG, JPG, JPEG, GIF, BMP, WEBP
   - Maximum file size: 16MB

2. **Select Number of Colors**
   - Use the Quick Select buttons (Top 3, 5, 8, 10) for common choices
   - Or manually enter a number between 1 and 20

3. **Extract Colors**
   - Click the "Extract Colors" button
   - Wait for the application to process your image

4. **View Results**
   - Color swatches will be displayed with their HEX and RGB values
   - Each color shows a preview box, HEX code, and RGB values

5. **Copy Color Values**
   - Click "Copy Hex" or "Copy RGB" next to any color
   - The value will be copied to your clipboard
   - A success notification will appear

6. **Download CSS File**
   - Click "Download CSS" to export the palette
   - The file will contain CSS variables like:
     ```css
     :root {
         --color-1: #hex1;
         --color-2: #hex2;
         ...
     }
     ```

## Project Structure

```
color-palette-generator/
├── app.py                 # Flask application (backend logic)
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Custom CSS (optional)
│   └── js/
│       └── script.js     # Custom JavaScript (optional)
└── README.md             # This file
```

## Technologies Used

- **Backend**: Flask 3.0.0
- **Image Processing**: Pillow (PIL) 10.1.0
- **Frontend**: Bootstrap 5.3.0
- **Icons**: Bootstrap Icons 1.11.0
- **JavaScript**: Vanilla JS (ES6+)

## How It Works

1. User uploads an image via the web interface
2. Flask receives the image and saves it temporarily
3. Pillow (PIL) opens and processes the image:
   - Converts to RGB color mode
   - Resizes for faster processing
   - Extracts all pixel data
4. Python's `Counter` counts color frequency
5. Most common colors are extracted and converted to HEX
6. Results are sent back to the frontend as JSON
7. JavaScript dynamically displays the color palette
8. Users can copy values or download as CSS

## Error Handling

The application handles various error scenarios:
- No file uploaded
- Invalid file type
- File too large (>16MB)
- Invalid number of colors (not between 1-20)
- Image processing errors

## Customization

### Change Default Number of Colors
Edit line in `templates/index.html`:
```html
<input type="number" ... value="5" ...>
```

### Change Maximum File Size
Edit line in `app.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Change this value
```

### Add More Quick Select Options
Add more buttons in `templates/index.html`:
```html
<button type="button" class="btn btn-outline-primary btn-sm quick-btn" data-value="12">Top 12</button>
```

## Troubleshooting

**Issue**: Port 5000 already in use
- **Solution**: Change the port in `app.py`: `app.run(debug=True, port=5001)`

**Issue**: Module not found errors
- **Solution**: Ensure you've activated the virtual environment and installed requirements

**Issue**: Image upload fails
- **Solution**: Check file size (<16MB) and format (supported types only)

## License

This project is free to use for educational and personal purposes.

## Support

For issues or questions, please check the error messages in the browser console or Flask terminal output.