# Quick Start Guide - Fashion AR Assistant

## 🚀 Getting Started in 5 Minutes

### 1. Setup Environment
```bash
# Navigate to project
cd d:\Downloads\Sambu_1

# Activate virtual environment
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Start Backend Server
```bash
cd backend
python app.py
```
✅ Backend running at: `http://localhost:5000`

### 3. Open Frontend
Open browser and navigate to:
```
http://localhost:5000/
```

### 4. Try It Out!
1. Go to "Analyze" section
2. Upload a full-body photo
3. Enter your height in cm
4. Click "Analyze Image"
5. Get personalized outfit recommendations!

---

## 📋 Requirements Checklist

- ✅ Python 3.8+
- ✅ Virtual environment setup (.venv)
- ✅ All packages from requirements.txt
- ✅ Modern web browser

## 🔧 Troubleshooting

### Backend won't start?
```bash
# Verify Python version
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check port 5000 is available
netstat -ano | findstr :5000
```

### No pose detected?
- Use clear, well-lit full-body photos
- Stand upright facing the camera
- Adjust pose until landmarks appear

### CORS errors?
Make sure you're accessing from correct address:
- http://localhost:5000
- Not localhost:3000 or other ports

---

## 📚 Key Features

### Body Analysis
- Upload photo → Get measurements
- Automatic body type detection
- Size recommendation

### Outfit Recommendations
- Dresses for your body type
- Accessory suggestions
- Hairstyle recommendations
- Complete coordinated outfits

### User Profile
- Save your preferences
- Get personalized recommendations
- Track your style profile

---

## 🎨 Customization

### Change Colors
Edit `frontend/static/style.css`:
```css
--primary-color: #ff6b9d;      /* Change to your color */
--secondary-color: #a8d8ff;
--accent-color: #ffd93d;
```

### Add New Body Types
Edit `backend/modules/recommendation_engine.py`:
```python
DRESS_DATABASE = {
    'your_body_type': {
        'casual': [...],
        'formal': [...]
    }
}
```

### Modify Recommendations
Update product databases in `recommendation_engine.py`:
- `DRESS_DATABASE`
- `ACCESSORY_DATABASE`
- `HAIRSTYLE_DATABASE`
- `COLOR_PALETTE`

---

## 🌟 Tips for Best Results

1. **Good Lighting**: Use natural light or well-lit indoor settings
2. **Full Body**: Ensure entire body is visible in photo
3. **Plain Background**: Background minimizes detection confusion
4. **Accurate Height**: Critical for proper measurements
5. **Straight Posture**: Stand naturally upright

---

## 📊 Understanding Results

### Measurements
- **Bust**: Chest measurement
- **Waist**: Narrowest part of torso
- **Hip**: Widest part of lower body
- **Shoulder Width**: Distance between shoulders
- **Other**: Arm, leg, and body proportions

### Body Types
- **Hourglass**: Curvy with defined waist
- **Pear**: Wider hips than shoulders
- **Apple**: Wider waist/belly
- **Rectangle**: Straight silhouette
- **Triangle**: Narrow shoulders, wide hips
- **Inverted Triangle**: Broad shoulders, narrow hips

### Confidence Scores
- **90-100%**: Excellent match
- **80-89%**: Very good match
- **70-79%**: Good match
- **Below 70%**: Check alternatives

---

## 🔌 API Testing

### Test Body Analysis
```bash
curl -X POST http://localhost:5000/api/health
```

### Get Recommendations
```bash
curl -X POST http://localhost:5000/api/recommendations/dresses \
  -H "Content-Type: application/json" \
  -d '{
    "body_type": "hourglass",
    "price_range": [0, 10000],
    "style_preference": "casual",
    "size": "M"
  }'
```

---

## 📱 Features Overview

### Analysis Page
```
[Upload Image] → [Enter Height] → [Analyze]
        ↓
    [Measurements] → [Body Type] → [Size]
```

### Recommendations Page
```
[Get Recommendations]
        ↓
    Filter by Style/Price
        ↓
[Dress] [Accessories] [Hairstyle]
```

### Profile Page
```
[Save Preferences]
    ↓
[Skin Tone]
[Face Shape]
[Hair Texture]
    ↓
[Personalized Recommendations]
```

---

## 🚦 Status Indicators

- 🟢 **Green**: Perfect/Excellent
- 🟡 **Yellow**: Good/Warning
- 🔴 **Red**: Tight/Issue

---

## 💡 Common Use Cases

### New User
1. Upload photo
2. Save profile
3. Get complete outfit

### Change Style
1. Update style filter
2. View recommendations
3. Check accessories

### Check Fit
1. Select item specs
2. Request fit prediction
3. Get size recommendation

---

## 📞 Help & Support

### Common Issues
1. **Backend not running**: Check port 5000
2. **No measurements**: Try different photo
3. **Slow performance**: Clear browser cache
4. **CORS errors**: Check frontend URL matches

### Need Help?
- Check README.md for detailed documentation
- Review API endpoints in documentation
- Check browser console for error messages

---

## 🎯 Next Steps

1. ✅ Complete setup
2. ✅ Upload first photo
3. ✅ Get recommendations
4. ✅ Save profile
5. ✅ Explore features
6. ✅ Customize settings

---

**Enjoy your personalized fashion assistant!** 👗✨
