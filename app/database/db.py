import sqlite3
import json
from flask import current_app

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(current_app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the SQLite database"""
    conn = sqlite3.connect(current_app.config['DATABASE'])
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS palettes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_data BLOB NOT NULL,
            colors TEXT NOT NULL,
            filename TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_palette_to_db(image_data, colors, filename):
    """Save a palette to the database"""
    conn = get_db_connection()
    c = conn.cursor()
    
    colors_json = json.dumps(colors)
    
    c.execute('''
        INSERT INTO palettes (image_data, colors, filename)
        VALUES (?, ?, ?)
    ''', (image_data, colors_json, filename))
    
    conn.commit()
    palette_id = c.lastrowid
    conn.close()
    
    return palette_id

def get_all_palettes():
    """Retrieve all saved palettes"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM palettes ORDER BY created_at DESC')
    rows = c.fetchall()
    conn.close()
    
    palettes = []
    for row in rows:
        palettes.append({
            'id': row['id'],
            'image_data': row['image_data'],
            'colors': json.loads(row['colors']),
            'filename': row['filename'],
            'created_at': row['created_at']
        })
    
    return palettes

def delete_palette_from_db(palette_id):
    """Delete a palette from the database"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('DELETE FROM palettes WHERE id = ?', (palette_id,))
    conn.commit()
    conn.close()