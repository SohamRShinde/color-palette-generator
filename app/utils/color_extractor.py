from PIL import Image
from collections import Counter

def rgb_to_hex(rgb):
    """Convert RGB tuple to hex color"""
    return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])

def color_distance(c1, c2):
    """Calculate Euclidean distance between two RGB colors"""
    return sum((a - b) ** 2 for a, b in zip(c1, c2)) ** 0.5

def quantize_color(rgb, factor=20):
    """Quantize RGB values to reduce similar colors"""
    return tuple(int(c / factor) * factor for c in rgb)

def extract_colors(image_path, num_colors=5):
    """Extract visually distinct colors from an image"""
    try:
        # Open image and convert to RGB
        img = Image.open(image_path)
        img = img.convert('RGB')
        
        # Resize image for faster processing
        img = img.resize((150, 150))
        
        # Get all pixels and quantize them to reduce similar shades
        pixels = list(img.getdata())
        quantized_pixels = [quantize_color(p) for p in pixels]
        
        # Count color frequencies
        color_counter = Counter(quantized_pixels)
        
        # Get more colors than requested (for filtering)
        candidate_colors = color_counter.most_common(num_colors * 5)
        
        # Select diverse colors using greedy algorithm
        selected_colors = []
        min_distance = 80  # Minimum distance between colors
        
        for color, count in candidate_colors:
            if len(selected_colors) == 0:
                # Always add the most common color first
                selected_colors.append((color, count))
            else:
                # Check if this color is different enough from selected colors
                is_distinct = all(
                    color_distance(color, selected[0]) >= min_distance
                    for selected in selected_colors
                )
                
                if is_distinct:
                    selected_colors.append((color, count))
                
                # Stop when we have enough colors
                if len(selected_colors) >= num_colors:
                    break
        
        # If we couldn't find enough distinct colors, lower the threshold
        if len(selected_colors) < num_colors:
            min_distance = 50
            selected_colors = []
            
            for color, count in candidate_colors:
                if len(selected_colors) == 0:
                    selected_colors.append((color, count))
                else:
                    is_distinct = all(
                        color_distance(color, selected[0]) >= min_distance
                        for selected in selected_colors
                    )
                    
                    if is_distinct:
                        selected_colors.append((color, count))
                    
                    if len(selected_colors) >= num_colors:
                        break
        
        # Format results
        colors = []
        for color, count in selected_colors:
            colors.append({
                'rgb': color,
                'hex': rgb_to_hex(color),
                'count': count
            })
        
        return colors
    except Exception as e:
        raise Exception(f"Error processing image: {str(e)}")