# Fashion AR Assistant - Comprehensive Documentation

## Project Overview

The **Fashion AR Assistant** is an intelligent AR-powered fashion recommendation system that combines:
- **Real-time Body Measurement**: Using pose estimation to detect body dimensions
- **Fit Prediction**: Analyzes if clothing will fit based on measurements
- **Personalized Recommendations**: Suggests dresses, accessories, and hairstyles based on body type
- **Virtual Styling**: Provides complete coordinated outfit suggestions

## Features

### 1. Body Analysis
- **Pose Estimation**: Uses MediaPipe to detect 33 body landmarks
- **Measurement Calculation**: Converts pixel-based pose data to actual measurements (cm)
- **Body Type Classification**: Classifies users into body shapes:
  - Hourglass (curves emphasized)
  - Pear (wider hips)
  - Apple (wider waist)
  - Rectangle (minimal curves)
  - Triangle (narrow shoulders, wider hips)
  - Inverted Triangle (broad shoulders, narrow hips)

### 2. Size Prediction
- Converts measurements to standard clothing sizes (XS-XXL)
- Provides fit analysis for each dimension
- Generates recommendations for size adjustments

### 3. Personalized Recommendations
- **Dress Recommendations**: Curated dresses for each body type and style
- **Accessory Matching**: Suggests bags, shoes, and jewelry
- **Hairstyle Suggestions**: Based on face shape and hair type
- **Complete Outfits**: Coordinated styling suggestions

### 4. Fit Prediction
- Predicts how well items will fit
- Provides confidence scores
- Suggests size alternatives

## Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Pose Estimation**: MediaPipe
- **Image Processing**: OpenCV
- **Database**: SQLite with SQLAlchemy ORM
- **Science Computing**: NumPy, SciPy

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with flexbox/grid
- **JavaScript**: Interactive functionality
- **Communication**: Fetch API for REST calls

## Project Structure

```
Sambu_1/
├── backend/
│   ├── app.py                      # Main Flask application
│   ├── database/
│   │   ├── __init__.py
│   │   ├── models.py               # SQLAlchemy models
│   │   └── db.py                   # Database utilities
│   └── modules/
│       ├── __init__.py
│       ├── pose_estimation.py      # MediaPipe-based pose detection
│       ├── body_measurement.py     # Measurement calculations
│       └── recommendation_engine.py # Recommendation logic
├── frontend/
│   ├── index.html                  # Main web interface
│   └── static/
│       ├── style.css               # Styling
│       └── script.js               # Client-side logic
├── models/                         # Pre-trained models (future)
├── data/                           # Data files (future)
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
└── README.md                       # Documentation
```

## ⚡ Quick Start - Terminal Commands (Copy & Paste)

### For Windows Users (PowerShell)

**Terminal 1 - Setup & Backend (First Time Only):**
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
pip install -r requirements.txt
cd backend
python app.py
```

**After first setup, just run this in Terminal 1:**
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
cd backend
python app.py
```

**Then open in browser:**
```
http://localhost:5000
```

---

### For Mac/Linux Users

**Terminal 1 - Setup & Backend (First Time Only):**
```bash
cd ~/Downloads/Sambu_1
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd backend
python app.py
```

**After first setup, just run this in Terminal 1:**
```bash
cd ~/Downloads/Sambu_1
source .venv/bin/activate
cd backend
python app.py
```

**Then open in browser:**
```
http://localhost:5000
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Modern web browser

### Detailed Step-by-Step Guide

#### Step 1: Navigate to Project
```bash
cd d:\Downloads\Sambu_1
```

#### Step 2: Create & Activate Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Or activate it (Mac/Linux)
source .venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

# First check if you have Python 3.11 installed
python3.11 --version#### Step 4: Configure Environment (Optional)
```bash
# Copy .env.example to .env
copy .env.example .env

# Edit .env with your settings (optional for development)
```

#### Step 5: Run Backend Server
**Keep this terminal running!**
```bash
cd backend
python app.py
# You should see:
# WARNING: This is a development server...
# Running on http://127.0.0.1:5000
```

#### Step 6: Open Frontend in Browser
Simply open your browser and go to:
```
http://localhost:5000
```

The website will load and you're ready to use the application! 🎉

---

### Troubleshooting Startup Issues

**Error: "ModuleNotFoundError"**
```bash
# Make sure you're in the .venv environment
.venv\Scripts\activate

# Then reinstall
pip install -r requirements.txt
```

**Error: "Port 5000 already in use"**
- Close other applications using port 5000
- Or change port in `backend/app.py` line at the end

**Website shows "refused to connect"**
- Make sure backend terminal is running (shows "Running on http://127.0.0.1:5000")
- Refresh browser (Ctrl+F5)

## API Endpoints

### Body Analysis
```
POST /api/analyze/body
Content-Type: multipart/form-data
- image: Image file
- height: User height in cm
- user_id: (optional) User identifier

Response: {
    "success": true,
    "measurements": {...},
    "body_type": "hourglass",
    "pose_data": {...}
}
```

### Dress Recommendations
```
POST /api/recommendations/dresses
Content-Type: application/json
{
    "body_type": "hourglass",
    "measurements": {...},
    "price_range": [0, 10000],
    "style_preference": "casual",
    "size": "M"
}

Response: {
    "success": true,
    "recommendations": [...],
    "count": 3
}
```

### Accessory Recommendations
```
POST /api/recommendations/accessories
{
    "body_type": "hourglass",
    "dress_style": "casual",
    "skin_tone": "medium",
    "color_palette": []
}
```

### Hairstyle Recommendations
```
POST /api/recommendations/hairstyle
{
    "body_type": "hourglass",
    "face_shape": "oval",
    "hair_texture": "straight",
    "skin_tone": "medium"
}
```

### Complete Outfit Recommendation
```
POST /api/recommendations/complete
{
    "body_type": "hourglass",
    "measurements": {...},
    "preferences": {...},
    "facial_features": {...}
}
```

### Fit Prediction
```
POST /api/fit-prediction
{
    "user_measurements": {"bust": 90, ...},
    "item_specs": {"bust_size": 90},
    "item_type": "dress"
}

Response: {
    "success": true,
    "fit": "perfect",
    "confidence": 0.95,
    "details": {...}
}
```

### User Profile
```
GET /api/user/profile?user_id=user123
POST /api/user/profile
{
    "user_id": "user123",
    "name": "Jane Doe",
    "body_type": "hourglass",
    "measurements": {...},
    "preferences": {...}
}
```

## Core Modules

### Pose Estimation (`pose_estimation.py`)
- Detects 33 body landmarks using MediaPipe
- Calculates distances and angles between keypoints
- Supports both static images and video frames
- Provides confidence scores for each landmark

**Key Methods:**
- `estimate_pose()`: Analyze image files
- `estimate_pose_from_array()`: Analyze numpy arrays
- `draw_pose_on_image()`: Visualize landmarks
- `get_distance()`: Calculate distances
- `get_angle()`: Calculate angles

### Body Measurement (`body_measurement.py`)
- Calculates 11 different body measurements:
  - Bust, Waist, Hip
  - Shoulder width, Arm length, Torso length
  - Leg length, Thigh/Calf circumference
  - Neck size

**Key Methods:**
- `calculate_measurements()`: Get body measurements
- `classify_body_type()`: Determine body shape
- `predict_size()`: Get clothing size
- `get_size_fit_details()`: Detailed fit analysis

### Recommendation Engine (`recommendation_engine.py`)
- Maintains database of recommendations
- Applies rules-based logic for personalization
- Scores recommendations based on compatibility
- Generates complete outfits

**Key Methods:**
- `recommend_dresses()`: Get dress suggestions
- `recommend_accessories()`: Get accessory suggestions
- `recommend_hairstyles()`: Get hairstyle suggestions
- `get_complete_outfit()`: Get coordinated outfit
- `predict_fit()`: Predict item fit

## Body Type Analysis

### Classification Criteria
Body types are determined by:
1. **Waist-to-Hip Ratio**: Relationship between waist and hip measurements
2. **Shoulder-to-Hip Ratio**: Relationship between shoulder and hip widths

### Recommendations by Type

**Hourglass** (Balanced curves)
- Best: Wrap dresses, fit-and-flare, bodycon
- Accessories: Waist belts, heels
- Why: Emphasizes natural curves and cinched waist

**Pear** (Wider hips/thighs)
- Best: A-line, flared skirts, maxi dresses
- Accessories: Hip belts, flats
- Why: Balances proportions, hides hips

**Apple** (Fuller midsection)
- Best: Empire waist, wrap, shirt dresses
- Accessories: Loose belts, comfortable flats
- Why: Hides belly, elongates torso

**Rectangle** (Minimal curves)
- Best: Peplum, belted, ruched dresses
- Accessories: Statement belts, varied styles
- Why: Creates curves and visual interest

**Triangle** (Broad shoulders, narrow hips)
- Best: Off-shoulder, flutter sleeve
- Accessories: Bold shoes, shoulder details
- Why: Emphasizes shoulders and draws attention up

**Inverted Triangle** (Narrow hips, broad shoulders)
- Best: Flared, A-line, mermaid dresses
- Accessories: Hip belts, bottom-heavy bags
- Why: Balances proportions at hip level

## Measurement Standards

### Standard Size Chart (cm)
| Size | Bust | Waist | Hip |
|------|------|-------|-----|
| XS | 80-85 | 60-65 | 85-90 |
| S | 85-90 | 65-70 | 90-95 |
| M | 90-95 | 70-75 | 95-100 |
| L | 95-100 | 75-80 | 100-105 |
| XL | 100-105 | 80-85 | 105-110 |
| XXL | 105-110 | 85-90 | 110-115 |

## Color Theory Integration

### By Skin Tone
**Fair Skin**: Jewel tones, pastels, reds, deep purples
**Medium Skin**: Earth tones, warm colors, oranges, golds
**Deep Skin**: Bold colors, jewel tones, warm metallics, vibrant hues

## Future Enhancements

1. **Virtual Try-On**: AR-based dress visualization
2. **Video Analysis**: Real-time measurements from video
3. **ML Models**: Deep learning for better fit prediction
4. **E-commerce Integration**: Direct shopping links
5. **Style Quiz**: Comprehensive style personality assessment
6. **Seasonal Recommendations**: Trending styles by season
7. **Price Filtering**: Filter by budget
8. **Brand Integration**: Partner with fashion brands
9. **User Community**: Share outfits and ratings
10. **Mobile App**: iOS/Android native applications

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'mediapipe'"
**Solution**: Run `pip install -r requirements.txt` again

### Issue: "No pose detected in image"
**Solution**: 
- Use full-body images with good lighting
- Ensure person is upright and facing camera
- Try different angles if pose is obscured

### Issue: CORS errors when calling API
**Solution**: Check `CORS_ORIGINS` in `.env` matches your frontend URL

### Issue: Database errors
**Solution**: Delete `fashion_assistant.db` and restart to reinitialize

## Performance Optimization

- **Caching**: Use Redis for frequent queries (future)
- **Image Compression**: Compress images before processing
- **Batch Processing**: Process multiple images in parallel
- **Model Caching**: Cache pose detection models in memory

## Security Considerations

- Validate file uploads (size, type)
- Sanitize user inputs
- Use HTTPS in production
- Implement rate limiting on API endpoints
- Store user data securely
- Add authentication for future features

## Contributors & Support

This is an open-source project. For issues or suggestions:
1. Check existing documentation
2. Review troubleshooting section
3. Open an issue with detailed description

## License

[Add your license here]

---

## 🚀 Quick Terminal Commands to Run

### **Windows (PowerShell) - First Time Setup:**
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
pip install -r requirements.txt
cd backend
python app.py
```

### **Windows - Every Time After:**
```bash
cd d:\Downloads\Sambu_1
.venv\Scripts\activate
cd backend
python app.py
```

### **Mac/Linux - First Time Setup:**
```bash
cd ~/Downloads/Sambu_1
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd backend
python app.py
```

### **Mac/Linux - Every Time After:**
```bash
cd ~/Downloads/Sambu_1
source .venv/bin/activate
cd backend
python app.py
```

### **Then Open in Browser:**
```
http://localhost:5000
```

### **Expected Output When Running:**
```
WARNING: This is a development server. Do not use it in production deployment.
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### **⚠️ Important Notes:**
- Keep the terminal running while using the application
- Don't close the terminal window - the website needs the backend server
- If you see "refused to connect", make sure the terminal shows "Running on http://127.0.0.1:5000"
- Press Ctrl+C in the terminal to stop the server

---

**Version**: 1.0
**Last Updated**: March 2024
**Status**: Production Ready
