// DOM elements
const loading = document.getElementById('loading');
const emptyState = document.getElementById('emptyState');
const palettesGrid = document.getElementById('palettesGrid');
const deleteModal = new bootstrap.Modal(document.getElementById('deleteModal'));
let paletteToDelete = null;

// Load palettes on page load
loadPalettes();

async function loadPalettes() {
    try {
        const response = await fetch('/get-palettes');
        const data = await response.json();

        loading.classList.add('d-none');

        if (!data.palettes || data.palettes.length === 0) {
            emptyState.classList.remove('d-none');
            return;
        }

        displayPalettes(data.palettes);

    } catch (error) {
        console.error('Error loading palettes:', error);
        loading.classList.add('d-none');
        emptyState.classList.remove('d-none');
    }
}

function displayPalettes(palettes) {
    palettesGrid.innerHTML = '';
    palettesGrid.classList.remove('d-none');

    palettes.forEach(palette => {
        const col = document.createElement('div');
        col.className = 'col-md-6 col-lg-4';

        const date = new Date(palette.created_at);
        const formattedDate = date.toLocaleDateString() + ' ' + date.toLocaleTimeString();

        // Create color swatches HTML
        const colorSwatches = palette.colors.map(color => 
            `<div class="color-swatch" style="background-color: ${color.hex};" title="${color.hex}"></div>`
        ).join('');

        col.innerHTML = `
            <div class="palette-card">
                <img src="data:image/png;base64,${palette.image_data}" class="palette-image" alt="${palette.filename}">
                <div class="d-flex">
                    ${colorSwatches}
                </div>
                <div class="palette-info">
                    <div class="d-flex justify-content-between align-items-start mb-2">
                        <div>
                            <h6 class="mb-1">${palette.filename}</h6>
                            <small class="text-muted">
                                <i class="bi bi-clock"></i> ${formattedDate}
                            </small>
                        </div>
                        <button class="btn btn-sm btn-outline-danger" onclick="confirmDelete(${palette.id})">
                            <i class="bi bi-trash"></i>
                        </button>
                    </div>
                    <div class="d-flex gap-2 flex-wrap">
                        ${palette.colors.map(color => `<span class="badge bg-secondary">${color.hex}</span>`).join('')}
                    </div>
                </div>
            </div>
        `;

        palettesGrid.appendChild(col);
    });
}

function confirmDelete(paletteId) {
    paletteToDelete = paletteId;
    deleteModal.show();
}

document.getElementById('confirmDeleteBtn').addEventListener('click', async () => {
    if (!paletteToDelete) return;

    try {
        const response = await fetch(`/delete-palette/${paletteToDelete}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            deleteModal.hide();
            // Reload palettes
            loading.classList.remove('d-none');
            palettesGrid.classList.add('d-none');
            emptyState.classList.add('d-none');
            loadPalettes();
        } else {
            alert('Failed to delete palette');
        }
    } catch (error) {
        alert('Error deleting palette: ' + error.message);
    }
});