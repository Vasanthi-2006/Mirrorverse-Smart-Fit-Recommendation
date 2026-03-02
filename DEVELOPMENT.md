# Development Guide - Fashion AR Assistant

## Development Environment Setup

### Prerequisites
- Python 3.8+
- Git (optional)
- Code editor (VS Code recommended)
- Postman (for API testing)

### Initial Setup
```bash
# Clone/navigate to project
cd d:\Downloads\Sambu_1

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
copy .env.example .env
```

## Project Structure Overview

```
Sambu_1/
├── backend/                      # Flask API server
│   ├── app.py                   # Main application
│   ├── database/                # Database layer
│   │   ├── models.py           # SQLAlchemy models
│   │   └── db.py               # Database initialization
│   └── modules/                # Core functionality
│       ├── pose_estimation.py  # MediaPipe integration
│       ├── body_measurement.py # Measurement calculations
│       └── recommendation_engine.py # Recommendation logic
├── frontend/                     # Web interface
│   ├── index.html              # Main page
│   └── static/
│       ├── style.css           # Styling
│       └── script.js           # Client-side logic
├── models/                       # Pre-trained models (future)
├── data/                        # Data files
├── tests/                       # Test suite (to add)
├── requirements.txt             # Python dependencies
├── .env.example                # Environment template
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick start guide
├── DEVELOPMENT.md              # This file
├── seed_database.py            # Database seeding
└── test_api.py                # API test suite
```

## Running the Application

### Option 1: Separate Terminals

**Terminal 1 - Backend:**
```bash
cd backend
python app.py
```

**Terminal 2 - Frontend:**
Access at `http://localhost:5000`

### Option 2: Single Command
```bash
python backend/app.py
```

## Frontend Development

### Editing HTML
File: `frontend/index.html`
- Add new sections inside appropriate `<section>` tags
- Update navigation menu in navbar
- Link new JS functions in script imports

### Editing CSS
File: `frontend/static/style.css`
- Update color variables at top: `:root { --primary-color: ... }`
- Add new component styles at bottom
- Keep responsive design in mind

### Editing JavaScript
File: `frontend/static/script.js`
- Update `API_BASE_URL` if backend URL changes
- Add new functions for new features
- Use error handling with try-catch

## Backend Development

### Adding New Endpoints

1. **Create endpoint in `app.py`:**
```python
@app.route('/api/new-endpoint', methods=['POST'])
def new_endpoint():
    try:
        data = request.get_json()
        # Your logic here
        return jsonify({'success': True}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

2. **Test with curl or Postman:**
```bash
curl -X POST http://localhost:5000/api/new-endpoint \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}'
```

### Adding New Models

Add to `backend/database/models.py`:
```python
class NewModel(db.Model):
    __tablename__ = 'new_models'
    id = db.Column(db.Integer, primary_key=True)
    # Add your fields...
```

### Extending Recommendation Logic

Edit `backend/modules/recommendation_engine.py`:
```python
def new_recommendation_method(self, param1, param2):
    """Your docstring"""
    # Your logic
    return results
```

## Testing

### Unit Testing
Create tests in `tests/test_modules.py`:
```python
import unittest
from backend.modules.body_measurement import BodyMeasurement

class TestBodyMeasurement(unittest.TestCase):
    def setUp(self):
        self.bm = BodyMeasurement()
    
    def test_calculate_measurements(self):
        # Your test logic
        pass
```

### API Testing
```bash
python test_api.py
```

### Manual Testing with Postman
1. Import API endpoints
2. Set base URL: `http://localhost:5000/api`
3. Create test collections for each feature

## Database Management

### Initialize Database
```bash
# First run automatically creates tables
python backend/app.py

# Or manually reset:
cd backend
python -c "from app import db, app; app.app_context().push(); db.create_all()"
```

### Seed Sample Data
```bash
python seed_database.py
```

### View Database Contents
```bash
# Using SQLite CLI
sqlite3 backend/fashion_assistant.db
.tables
.schema users
SELECT * FROM users;
```

## Performance Optimization

### Caching
```python
# Add caching for recommendations
from functools import lru_cache

@lru_cache(maxsize=128)
def recommend_dresses(...):
    # Cached results
    pass
```

### Database Optimization
- Add indexes for frequently queried columns
- Use pagination for large result sets

### Image Processing
- Compress images before processing
- Cache pose estimation results
- Use background jobs for heavy processing

## Debugging

### Enable Debug Mode
1. Set in `.env`:
```
FLASK_DEBUG=True
```

2. Run with debug:
```bash
python -m flask run --debug
```

### Logging
Add logging to track issues:
```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
logger.info("Info message")
logger.error("Error message")
```

### Browser Developer Tools
- Press F12 in browser
- Check Console for JavaScript errors
- Check Network tab for API calls
- Use Debugger for step-by-step execution

### API Debugging with Curl
```bash
# Verbose output
curl -v http://localhost:5000/api/health

# Show response headers
curl -i http://localhost:5000/api/health

# POST with JSON
curl -X POST http://localhost:5000/api/endpoint \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}' -v
```

## Common Development Tasks

### Add New Body Type
1. Add to `BODY_TYPE_RULES` in `body_measurement.py`
2. Add recommendations to `DRESS_DATABASE` in `recommendation_engine.py`
3. Add accessories to `ACCESSORY_DATABASE`
4. Update hairstyles in `HAIRSTYLE_DATABASE`

### Change API Response Format
Edit response JSON in relevant endpoint

### Add Authentication
```python
from functools import wraps

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not request.headers.get('Authorization'):
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated
```

### Add Error Handling
```python
@app.errorhandler(400)
def bad_request(e):
    return jsonify({'error': 'Bad request'}), 400

@app.errorhandler(500)
def server_error(e):
    logger.error(f"Server error: {str(e)}")
    return jsonify({'error': 'Server error'}), 500
```

## Code Style Guidelines

### Python (PEP 8)
```python
# Good
def calculate_measurements(pose_data: Dict, height: float) -> Dict:
    """Calculate body measurements from pose data."""
    result = {}
    # Implementation
    return result

# Explanation
class BodyMeasurement:
    """Class for calculating body measurements."""
    
    def __init__(self):
        """Initialize BodyMeasurement."""
        pass
```

### JavaScript
```javascript
// Good
function analyzeImage() {
    const imageInput = document.getElementById('imageInput');
    const height = parseFloat(document.getElementById('userHeight').value);
    // Implementation
}

// Use camelCase for variables
const userHeight = 170;

// Use descriptive names
const measurementsList = [];
```

### CSS
```css
/* Good */
.measurement-item {
    background: #f9f9f9;
    padding: 1.5rem;
    border-radius: 8px;
}

/* Use semantic class names */
.btn-primary { }
.measurement-box { }
.outfit-card { }
```

## Git Workflow (if using Git)

```bash
# Create branch for feature
git checkout -b feature/new-feature

# Make changes
# ...

# Commit changes
git add .
git commit -m "Add new feature description"

# Push to remote
git push origin feature/new-feature

# Create pull request
# Review and merge
```

## Deployment Preparation

### Pre-deployment Checklist
- [ ] All tests passing
- [ ] Database migrations applied
- [ ] Environment variables set
- [ ] No debug mode enabled
- [ ] CORS configured for production
- [ ] Error handling complete
- [ ] Performance optimized

### Production Considerations
- Use production WSGI server (Gunicorn)
- Enable HTTPS/SSL
- Use environment variables for secrets
- Implement rate limiting
- Add authentication
- Set up logging and monitoring
- Use production database (PostgreSQL)

## Documentation

### Code Comments
```python
# Single-line comment for brief explanations

"""
Multi-line docstring for functions/classes
explaining purpose, parameters, and return value
"""

def example_function(param1, param2):
    """Brief description.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        SomeException: When something happens
    """
    pass
```

### Update Documentation When
- Adding new endpoints
- Changing response formats
- Adding new features
- Fixing bugs

## Resources

- Flask Documentation: https://flask.palletsprojects.com/
- MediaPipe: https://mediapipe.dev/
- SQLAlchemy: https://docs.sqlalchemy.org/
- JavaScript MDN: https://developer.mozilla.org/
- Python Docs: https://docs.python.org/3/

## Getting Help

1. Check existing documentation
2. Review code comments
3. Test with sample data
4. Check API responses in browser console
5. Use logging for debugging
6. Review commit history for context

## Next Steps

1. Setup development environment
2. Run application
3. Explore codebase
4. Make small changes
5. Test thoroughly
6. Document changes
7. Commit and push

---

Happy coding! 🚀
