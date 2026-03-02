# Troubleshooting Guide - Fashion AR Assistant

## Common Issues & Solutions

### Installation & Setup Issues

#### ❌ "ModuleNotFoundError: No module named 'mediapipe'"

**Cause**: Dependencies not installed or virtual environment not activated

**Solution**:
```bash
# Make sure virtual environment is activated
.venv\Scripts\activate

# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall

# Verify installation
python -c "import mediapipe; print(mediapipe.__version__)"
```

---

#### ❌ "Python version not compatible"

**Cause**: Running Python 3.7 or older

**Solution**:
```bash
# Check Python version
python --version

# Should be 3.8 or higher
# If not, download from python.org and reinstall
```

---

#### ❌ "Port 5000 already in use"

**Cause**: Another application using port 5000

**Solution - Option 1 (Kill process)**:
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F
```

**Solution - Option 2 (Use different port)**:
Edit `backend/app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)  # Changed from 5000
```

Then access: `http://localhost:8000`

---

### Backend Issues

#### ❌ "No module named 'flask'"

**Cause**: Flask not installed

**Solution**:
```bash
pip install flask==2.3.2
```

---

#### ❌ "Cannot find 'app.py'"

**Cause**: Running from wrong directory

**Solution**:
```bash
# Navigate to backend directory first
cd d:\Downloads\Sambu_1\backend

# Then run
python app.py
```

---

#### ❌ "Database error: disk I/O error"

**Cause**: Database file locked or corrupt

**Solution**:
```bash
# Delete existing database
del backend\fashion_assistant.db

# Restart application (creates new database)
python backend\app.py
```

---

#### ❌ "CORS error in browser console"

**Cause**: Frontend and backend on different URLs

**Solution**:
Ensure you're accessing:
- `http://localhost:5000` (NOT localhost:3000, localhost:80, etc.)

Or update API URL in `frontend/static/script.js`:
```javascript
const API_BASE_URL = 'http://localhost:8000/api';  // Update if you changed port
```

---

### Frontend Issues

#### ❌ "Cannot upload image or file input not working"

**Cause**: JavaScript not loaded or browser incompatibility

**Solution**:
1. Clear browser cache (Ctrl+Shift+Del)
2. Hard refresh (Ctrl+F5)
3. Try different browser
4. Check browser console for errors (F12)

---

#### ❌ "Measurements showing as '-' or not updating"

**Cause**: API not responding or image not analyzed

**Solution**:
1. Check backend is running:
   ```bash
   curl http://localhost:5000/api/health
   ```
2. Check browser console for errors (F12)
3. Try with a different image
4. Check image file size (must be under 50MB)

---

#### ❌ "Styling looks broken/CSS not loading"

**Cause**: CSS file not found

**Solution**:
Verify file exists:
```bash
# Should exist
frontend\static\style.css
```

If missing, recreate from documentation.

---

#### ❌ "JavaScript functions are undefined"

**Cause**: JavaScript file not loaded

**Solution**:
1. Verify file exists:
   ```bash
   frontend\static\script.js
   ```
2. Check browser console (F12)
3. Clear cache and refresh

---

### Image Analysis Issues

#### ❌ "Error: Could not detect pose in image"

**Cause**: Image quality, no full body visible, or bad lighting

**Solution**:
1. Use clear, well-lit photos
2. Ensure entire body is visible
3. Stand facing camera
4. Try with plain background
5. Adjust height input

---

#### ❌ "Measurements seem incorrect"

**Cause**: Height input is wrong or pose detection issue

**Solution**:
1. Verify you entered correct height in cm
2. Take photo from distance (full body)
3. Stand straight and balanced
4. Ensure good lighting

---

#### ❌ "Pose landmarks not detected"

**Cause**: Image doesn't show clear human figure

**Solution**:
- Use full-body photo (head to feet)
- Good lighting
- Person facing camera
- No extreme angles
- Plain, uncluttered background

---

### Recommendation Issues

#### ❌ "No recommendations showing"

**Cause**: Body type not identified or database empty

**Solution**:
1. First analyze image to get body type
2. Click "Get Outfit Recommendations" only after analysis
3. Seed database:
   ```bash
   python seed_database.py
   ```

---

#### ❌ "Same recommendations showing repeatedly"

**Cause**: Limited data in recommendation database

**Solution**:
Seed with more data:
```bash
python seed_database.py
```

Or add custom recommendations in `backend/modules/recommendation_engine.py`

---

### API Issues

#### ❌ "API returns 404 Not Found"

**Cause**: Wrong endpoint URL or typo

**Solution**:
Check endpoint paths in API_DOCUMENTATION.md (exact spelling, case-sensitive):
```
Correct:   /api/analyze/body
Wrong:     /api/analyze_body
```

---

#### ❌ "API returns 400 Bad Request"

**Cause**: Missing required parameters or wrong format

**Solution**:
1. Check API_DOCUMENTATION.md for required fields
2. Verify JSON format is correct
3. Ensure required parameters included
4. Check parameter types (string vs number)

---

#### ❌ "API returns 500 Server Error"

**Cause**: Backend error, check logs

**Solution**:
1. Look at backend console output
2. Check error message
3. Verify input is correct
4. Try simpler request first
5. Restart backend

---

#### ❌ "Timeout waiting for API response"

**Cause**: Large file, slow network, or processing taking too long

**Solution**:
1. Check file size (must be under 50MB)
2. Try with smaller image
3. Check network connection
4. Wait longer before timing out
5. Restart backend

---

### Database Issues

#### ❌ "Users table not created"

**Cause**: Database initialization failed

**Solution**:
```bash
# Delete old database
del backend\fashion_assistant.db

# Restart Flask app (creates new database)
python backend\app.py

# Initialize data
python seed_database.py
```

---

#### ❌ "Cannot save user profile"

**Cause**: Database permission or connection issue

**Solution**:
1. Delete database file
2. Restart backend
3. Try again

---

### Docker Issues

#### ❌ "Docker command not found"

**Cause**: Docker not installed

**Solution**:
Download Docker Desktop:
- Windows: https://www.docker.com/products/docker-desktop
- Install and restart computer

---

#### ❌ "Port already in use in Docker"

**Cause**: Port already allocated

**Solution**:
Edit `docker-compose.yml`:
```yaml
services:
  backend:
    ports:
      - "8000:5000"  # Changed from 5000:5000
```

---

#### ❌ "Docker build fails"

**Cause**: Dependency installation issue

**Solution**:
```bash
# Force rebuild without cache
docker-compose build --no-cache

# Or rebuild specific service
docker-compose build --no-cache backend
```

---

### Performance Issues

#### ❌ "Application is very slow"

**Cause**: Large images, slow network, or many users

**Solution**:
1. Compress images before upload
2. Close other applications
3. Check internet connection
4. Upgrade server resources
5. Implement caching

---

#### ❌ "Scrolling or interactions are laggy"

**Cause**: Browser rendering issue

**Solution**:
1. Close other tabs/windows
2. Clear browser cache
3. Disable browser extensions
4. Use modern browser (Chrome, Firefox, Edge)
5. Restart browser

---

### Browser Compatibility

#### ❌ "Site not working in Internet Explorer"

**Cause**: IE doesn't support modern features

**Solution**:
Use modern browser:
- Chrome (recommended)
- Firefox
- Edge
- Safari

---

#### ❌ "Works on desktop but not mobile"

**Cause**: Mobile browser limitations or responsive design issue

**Solution**:
1. Use latest mobile browser
2.Ensure full-body photos for measurements
3. Try portrait mode
4. Check browser permissions (camera, files)

---

## Debugging Tips

### Enabling Debug Mode

1. **Python Backend**:
   ```python
   # In backend/app.py
   app.run(debug=True)  # Enables detailed error messages
   ```

2. **Flask Logging**:
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

3. **Browser Developer Tools**:
   - Press F12
   - Check Console tab for errors
   - Check Network tab for API calls

### Using Developer Tools

**Step 1**: Open Developer Tools (F12)

**Step 2**: Check Console tab
- JavaScript errors appear here
- API responses shown
- Warning messages

**Step 3**: Check Network tab
- See all HTTP requests
- Response status codes
- Response data

**Step 4**: Check Network requests
- Click API call
- View request headers
- View response body

### Checking Backend Logs

Look at the terminal where you ran:
```bash
python backend/app.py
```

All API calls and errors are logged there.

---

## Testing Endpoints with Curl

### Test Health Endpoint
```bash
curl http://localhost:5000/api/health
```

Expected response:
```json
{"status": "healthy", "timestamp": "..."}
```

### Test with Postman
1. Download Postman
2. Create new request
3. Set method to POST
4. Set URL to endpoint
5. Add JSON body
6. Click Send

---

## Getting Help

### Checklist Before Asking for Help
- ✅ Checked documentation
- ✅ Restarted application
- ✅ Checked browser console (F12)
- ✅ Verified file paths are correct
- ✅ Confirmed backend is running
- ✅ Tried with different image
- ✅ Cleared browser cache

### When Reporting Issues
Include:
1. Exact error message
2. Steps to reproduce
3. Screenshots if helpful
4. Backend console output
5. Browser console output (F12)
6. Operating system/browser version

---

## FAQ

### Q: How do I change the default body type predictions?
**A**: Edit `backend/modules/body_measurement.py` and update `BODY_TYPE_RULES`

### Q: How do I add new dresses to recommendations?
**A**: Edit `backend/modules/recommendation_engine.py` and update `DRESS_DATABASE`

### Q: Why are measurements not accurate?
**A**: Accuracy depends on photo quality. Use well-lit, full-body photos.

### Q: Can I use the system with video?
**A**: Currently supports static images. Video feature coming in v1.1

### Q: How are multiple users handled?
**A**: Each user gets unique ID saved in profile

### Q: Is my data private?
**A**: Data stored locally in SQLite. No external transmission.

### Q: Can I deploy to cloud?
**A**: Yes, Docker image ready for AWS/GCP/Azure

### Q: What if I want to customize recommendations?
**A**: All recommendation logic in `recommendation_engine.py` - fully customizable

---

## Performance Optimization

### Frontend Optimization
```javascript
// Clear old measurements before new analysis
document.getElementById('resultsSection').style.display = 'none';
```

### Backend Optimization
```python
# Enable caching for frequent queries
from functools import lru_cache

@lru_cache(maxsize=128)
def recommend_dresses(...):
    pass
```

### Database Optimization
```python
# Add indexes to database
db.Index('idx_user_id', User.user_id)
```

---

## System Requirements

### Minimum
- Python 3.8+
- 2GB RAM
- 500MB disk space
- Modern web browser

### Recommended
- Python 3.10+
- 4GB RAM
- 2GB disk space
- Chrome/Firefox latest version

---

## Additional Resources

- Python Documentation: https://docs.python.org/3/
- Flask Documentation: https://flask.palletsprojects.com/
- MediaPipe Documentation: https://mediapipe.dev/
- JavaScript MDN: https://developer.mozilla.org/

---

**Last Updated**: March 2024
**Version**: 1.0
**Status**: Comprehensive Troubleshooting Guide
