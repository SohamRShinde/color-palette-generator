// Global variables
let extractedColors = [];
let currentImageData = null;
let currentFilename = null;

// DOM elements
const uploadArea = document.getElementById('uploadArea');
const imageInput = document.getElementById('imageInput');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const uploadForm = document.getElementById('uploadForm');
const loading = document.getElementById('loading');
const errorAlert = document.getElementById('errorAlert');
const results = document.getElementById('results');
const colorPalette = document.getElementById('colorPalette');
const numColors = document.getElementById('numColors');
const copyToast = new bootstrap.Toast(document.getElementById('copyToast'));
const saveToast = new bootstrap.Toast(document.getElementById('saveToast'));

// Upload area click handler
uploadArea.addEventListener('click', () => imageInput.click());

// Drag and drop handlers
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#667eea';
    uploadArea.style.backgroundColor = '#f8f9fa';
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.style.borderColor = '#dee2e6';
    uploadArea.style.backgroundColor = '';
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#dee2e6';
    uploadArea.style.backgroundColor = '';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        imageInput.files = files;
        handleImageSelect();
    }
});

// Image input change handler
imageInput.addEventListener('change', handleImageSelect);

function handleImageSelect() {
    const file = imageInput.files[0];
    if (file) {
        currentFilename = file.name;
        const reader = new FileReader();
        reader.onload = (e) => {
            currentImageData = e.target.result;
            previewImg.src = e.target.result;
            imagePreview.classList.remove('d-none');
        };
        reader.readAsDataURL(file);
    }
}

// Quick select buttons
document.querySelectorAll('.quick-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        numColors.value = btn.dataset.value;
        // Visual feedback
        document.querySelectorAll('.quick-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
    });
});

// Form submission
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Hide previous results and errors
    results.classList.add('d-none');
    errorAlert.classList.add('d-none');
    
    // Show loading
    loading.classList.remove('d-none');
    
    const formData = new FormData(uploadForm);
    
    try {
        const response = await fetch('/extract', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }
        
        extractedColors = data.colors;
        displayColors(data.colors);
        
    } catch (error) {
        errorAlert.textContent = error.message;
        errorAlert.classList.remove('d-none');
    } finally {
        loading.classList.add('d-none');
    }
});

function displayColors(colors) {
    colorPalette.innerHTML = '';
    
    colors.forEach((color, index) => {
        const colorCard = document.createElement('div');
        colorCard.className = 'col-md-6 col-lg-4 mb-4';
        
        const rgbString = `rgb(${color.rgb[0]}, ${color.rgb[1]}, ${color.rgb[2]})`;
        
        colorCard.innerHTML = `
            <div class="color-box" style="background-color: ${color.hex};"></div>
            <div class="color-info text-center">
                <div class="mb-2">
                    <strong>Color ${index + 1}</strong>
                </div>
                <div class="mb-1">
                    <code>${color.hex}</code>
                    <button class="btn btn-sm btn-outline-primary btn-copy ms-2" onclick="copyToClipboard('${color.hex}', 'hex')">
                        <i class="bi bi-clipboard"></i> Copy Hex
                    </button>
                </div>
                <div>
                    <code>${rgbString}</code>
                    <button class="btn btn-sm btn-outline-secondary btn-copy ms-2" onclick="copyToClipboard('${rgbString}', 'rgb')">
                        <i class="bi bi-clipboard"></i> Copy RGB
                    </button>
                </div>
            </div>
        `;
        
        colorPalette.appendChild(colorCard);
    });
    
    results.classList.remove('d-none');
}

function copyToClipboard(text, type) {
    navigator.clipboard.writeText(text).then(() => {
        copyToast.show();
    }).catch(err => {
        alert('Failed to copy: ' + err);
    });
}

// Download CSS button
document.getElementById('downloadCssBtn').addEventListener('click', async () => {
    if (extractedColors.length === 0) {
        alert('No colors to download');
        return;
    }
    
    try {
        const response = await fetch('/download-css', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ colors: extractedColors })
        });
        
        if (!response.ok) {
            throw new Error('Failed to download CSS');
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'color-palette.css';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
    } catch (error) {
        alert('Error downloading CSS: ' + error.message);
    }
});

// Save palette button
document.getElementById('savePaletteBtn').addEventListener('click', async () => {
    if (extractedColors.length === 0 || !currentImageData) {
        alert('No palette to save');
        return;
    }
    
    try {
        const response = await fetch('/save-palette', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                colors: extractedColors,
                imageData: currentImageData,
                filename: currentFilename || 'image.png'
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to save palette');
        }
        
        saveToast.show();
        
    } catch (error) {
        alert('Error saving palette: ' + error.message);
    }
});