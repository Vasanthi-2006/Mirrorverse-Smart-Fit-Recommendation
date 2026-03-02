// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Global variables
let userMeasurements = {};
let bodyType = '';
let userSize = '';
let allRecommendations = {
    dresses: [],
    accessories: [],
    hairstyles: []
};

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    const imageInput = document.getElementById('imageInput');
    const uploadLabel = document.querySelector('.upload-label').parentElement;

    // File input change
    imageInput.addEventListener('change', handleImageSelect);

    // Drag and drop
    uploadLabel.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadLabel.style.background = '#fff0f7';
    });

    uploadLabel.addEventListener('dragleave', () => {
        uploadLabel.style.background = '#fff9fb';
    });

    uploadLabel.addEventListener('drop', (e) => {
        e.preventDefault();
        const files = e.dataTransfer.files;
        imageInput.files = files;
        handleImageSelect();
    });
}

// Handle image selection
function handleImageSelect() {
    const imageInput = document.getElementById('imageInput');
    const file = imageInput.files[0];

    if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            const previewImage = document.getElementById('previewImage');
            const analyzeBtn = document.getElementById('analyzeBtn');
            
            previewImage.src = e.target.result;
            previewImage.style.display = 'block';
            analyzeBtn.style.display = 'inline-flex';
        };
        reader.readAsDataURL(file);
    }
}

// Analyze image
async function analyzeImage() {
    const imageInput = document.getElementById('imageInput');
    const height = parseFloat(document.getElementById('userHeight').value);

    if (!imageInput.files[0]) {
        alert('Please select an image');
        return;
    }

    if (!height || height < 100 || height > 250) {
        alert('Please enter a valid height');
        return;
    }

    const formData = new FormData();
    formData.append('image', imageInput.files[0]);
    formData.append('height', height);

    showSpinner(true);

    try {
        const response = await fetch(`${API_BASE_URL}/analyze/body`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            // Store measurements
            userMeasurements = data.measurements;
            bodyType = data.body_type.body_type;

            // Calculate size
            userSize = calculateSize(data.measurements);

            // Display results
            displayMeasurements(data.measurements, data.body_type);
            showSpinner(false);
            document.getElementById('resultsSection').style.display = 'block';
            scrollTo('analyze');
        } else {
            alert('Error analyzing image: ' + data.error);
            showSpinner(false);
        }
    } catch (error) {
        alert('Error: ' + error.message);
        showSpinner(false);
    }
}

// Display measurements
function displayMeasurements(measurements, bodyTypeData) {
    document.getElementById('bustResult').textContent = measurements.bust + ' cm';
    document.getElementById('waistResult').textContent = measurements.waist + ' cm';
    document.getElementById('hipResult').textContent = measurements.hip + ' cm';
    document.getElementById('heightResult').textContent = measurements.height + ' cm';
    document.getElementById('bodyTypeResult').textContent = bodyTypeData.body_type;
    document.getElementById('sizeResult').textContent = userSize;
}

// Calculate size based on measurements
function calculateSize(measurements) {
    const bust = measurements.bust;
    
    if (bust < 85) return 'XS';
    if (bust < 90) return 'S';
    if (bust < 95) return 'M';
    if (bust < 100) return 'L';
    if (bust < 105) return 'XL';
    return 'XXL';
}

// Get recommendations
async function getRecommendations() {
    const style = document.getElementById('styleFilter')?.value || 'casual';
    const skinTone = document.getElementById('userSkinTone')?.value || 'medium';
    const faceShape = document.getElementById('userFaceShape')?.value || 'oval';
    const hairTexture = document.getElementById('userHairTexture')?.value || 'straight';

    showSpinner(true);

    try {
        const requests = [
            fetch(`${API_BASE_URL}/recommendations/dresses`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    body_type: bodyType,
                    measurements: userMeasurements,
                    price_range: [0, 10000],
                    style_preference: style,
                    size: userSize
                })
            }),
            fetch(`${API_BASE_URL}/recommendations/accessories`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    body_type: bodyType,
                    dress_style: style,
                    skin_tone: skinTone
                })
            }),
            fetch(`${API_BASE_URL}/recommendations/hairstyle`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    body_type: bodyType,
                    face_shape: faceShape,
                    hair_texture: hairTexture,
                    skin_tone: skinTone
                })
            })
        ];

        const responses = await Promise.all(requests);
        const results = await Promise.all(responses.map(r => r.json()));

        allRecommendations = {
            dresses: results[0].recommendations || [],
            accessories: results[1].recommendations || [],
            hairstyles: results[2].recommendations || []
        };

        // Store in localStorage
        localStorage.setItem('userMeasurements', JSON.stringify(userMeasurements));
        localStorage.setItem('bodyType', bodyType);
        localStorage.setItem('userSize', userSize);
        localStorage.setItem('allRecommendations', JSON.stringify(allRecommendations));

        showSpinner(false);
        // Navigate to outfits page
        window.location.href = 'outfits.html';
    } catch (error) {
        alert('Error fetching recommendations: ' + error.message);
        showSpinner(false);
    }
}

// Display recommendations
function displayRecommendations() {
    const container = document.getElementById('outfitContainer');
    if (!container) return; // Exit if container doesn't exist
    
    container.innerHTML = '';

    // Create outfit cards
    const maxOutfits = Math.max(
        allRecommendations.dresses.length,
        allRecommendations.hairstyles.length
    );

    for (let i = 0; i < maxOutfits; i++) {
        const dress = allRecommendations.dresses[i] || {};
        const hairstyle = allRecommendations.hairstyles[i] || {};
        const accessories = allRecommendations.accessories.slice(i * 2, i * 2 + 2) || [];

        const card = createOutfitCard(dress, hairstyle, accessories, i + 1);
        container.appendChild(card);
    }
}

// Create outfit card
function createOutfitCard(dress, hairstyle, accessories, index) {
    const card = document.createElement('div');
    card.className = 'outfit-card';

    const accessoryList = accessories
        .map(a => a.name)
        .join(', ') || 'Various accessories';

    card.innerHTML = `
        <div class="card-header">
            <h3>Complete Outfit #${index}</h3>
            <p>${dress.style || 'Mixed'} Style</p>
        </div>
        <div class="card-body">
            <h4>Dress</h4>
            <p><strong>${dress.name || 'Recommended Dress'}</strong></p>
            ${dress.benefits ? `
                <ul class="benefits">
                    ${dress.benefits.map(b => `<li>${b}</li>`).join('')}
                </ul>
            ` : ''}
            
            <h4 style="margin-top: 1rem;">Hairstyle</h4>
            <p><strong>${hairstyle.name || 'Recommended Style'}</strong></p>
            <p style="font-size: 0.9rem; color: #666;">
                Face Shape: ${hairstyle.face_shape || 'Oval'}<br>
                Maintenance: ${hairstyle.maintenance || 'Medium'}
            </p>

            <h4 style="margin-top: 1rem;">Accessories</h4>
            <p>${accessoryList}</p>

            <div style="margin-top: 1rem;">
                ${dress.benefits ? `
                    <span class="badge">Size: ${dress.recommended_size}</span>
                ` : ''}
                ${dress.confidence_score ? `
                    <span class="badge">Match: ${Math.round(dress.confidence_score * 100)}%</span>
                ` : ''}
            </div>
        </div>
        <div class="card-footer">
            ${dress.price_range ? `
                <div class="price">₹${dress.price_range[0]} - ₹${dress.price_range[1]}</div>
            ` : ''}
            <button class="btn btn-primary" onclick="alert('Add to cart feature coming soon!')">
                <i class="fas fa-shopping-bag"></i> Add to Cart
            </button>
        </div>
    `;

    return card;
}

// Filter recommendations
function filterRecommendations() {
    const style = document.getElementById('styleFilter').value;
    const price = document.getElementById('priceFilter').value;

    const container = document.getElementById('outfitContainer');
    const cards = container.querySelectorAll('.outfit-card');

    cards.forEach(card => {
        let show = true;

        if (style) {
            const cardStyle = card.querySelector('.card-header p').textContent.toLowerCase();
            show = show && cardStyle.includes(style);
        }

        // TODO: Implement price filtering

        card.style.display = show ? 'block' : 'none';
    });
}

// Save profile
async function saveProfile() {
    const name = document.getElementById('userName').value;
    const skinTone = document.getElementById('userSkinTone').value;
    const faceShape = document.getElementById('userFaceShape').value;
    const hairTexture = document.getElementById('userHairTexture').value;

    const profileData = {
        user_id: 'user_' + Date.now(),
        name: name || 'Anonymous',
        body_type: bodyType,
        measurements: userMeasurements,
        preferences: {
            skin_tone: skinTone,
            face_shape: faceShape,
            hair_texture: hairTexture
        }
    };

    try {
        const response = await fetch(`${API_BASE_URL}/user/profile`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(profileData)
        });

        const data = await response.json();

        if (data.success) {
            alert('Profile saved successfully!');
        } else {
            alert('Error saving profile: ' + data.error);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Utility functions
function showSpinner(show) {
    const spinner = document.getElementById('loadingSpinner');
    if (show) {
        spinner.style.display = 'block';
    } else {
        spinner.style.display = 'none';
    }
}

function scrollTo(section) {
    const element = document.getElementById(section);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

// Update active nav link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', function() {
        document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
        this.classList.add('active');
    });
});
