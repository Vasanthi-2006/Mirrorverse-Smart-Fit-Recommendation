# Technical Architecture - Fashion AR Assistant

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE (Frontend)                │
│  HTML5 | CSS3 | JavaScript | Responsive Web Design              │
├─────────────────────────────────────────────────────────────────┤
│                    Image Upload & Display Layer                  │
│  • File input with drag-drop support                             │
│  • Preview image before processing                               │
│  • Display measurements in real-time                             │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP/REST
                             │ JSON
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    API Gateway & Routing (Flask)                 │
│ Route Management | Error Handling | CORS | Request Validation   │
├─────────────────────────────────────────────────────────────────┤
│ GET /api/health                                                  │
│ POST /api/analyze/body                                           │
│ POST /api/recommendations/*                                      │
│ GET|POST /api/user/profile                                       │
│ POST /api/fit-prediction                                         │
└────────────────────────────┬────────────────────────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
  │ Pose Module  │   │ Measurement  │   │ Recommendation
  │ (MediaPipe)  │   │   Module     │   │  Engine
  │              │   │              │   │
  │ • Landmark   │   │ • Calc       │   │ • Rule-based
  │   detection  │   │   distances  │   │   logic
  │ • Keypoint   │   │ • Classify   │   │ • Database
  │   extraction │   │   body type  │   │   queries
  │ • Confidence │   │ • Size       │   │ • Scoring
  │   scoring    │   │   prediction │   │ • Curation
  └──────────────┘   └──────────────┘   └──────────────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────┐ ┌──────────────────┐ ┌─────────────┐
│   Database      │ │   Product Data   │ │  File       │
│   (SQLite)      │ │   (In-memory DB) │ │  Storage    │
│                 │ │                  │ │             │
│ • Users         │ │ Dress catalog    │ │ Upload dir  │
│ • Products      │ │ Accessories      │ │ Temp files  │
│ • Accessories   │ │ Hairstyles       │ │             │
│ • Hairstyles    │ │ Color palettes   │ │             │
│ • Recommendations
└─────────────────┘ └──────────────────┘ └─────────────┘
```

## Component Details

### Frontend Layer

#### HTML Structure
```
index.html
├── Navbar
├── Hero Section
├── Analyze Section
│   ├── Image Upload
│   ├── Height Input
│   └── Results Display
├── Recommendations Section
│   ├── Filters
│   └── Outfit Cards
├── Profile Section
│   └── User Preferences
└── Footer
```

#### CSS Architecture
```css
Variables:
├── Colors (primary, secondary, accent)
├── Spacing
├── Typography
└── Responsive breakpoints

Components:
├── Navbar styling
├── Cards and containers
├── Forms and inputs
├── Buttons and states
└── Responsive grid layouts
```

#### JavaScript Modules
```javascript
Functions:
├── Image Handling
│   ├── File selection
│   └── Preview display
├── API Communication
│   ├── Fetch requests
│   └── Error handling
├── Data Processing
│   ├── Form validation
│   └── Data transformation
├── UI Manipulation
│   ├── Element updates
│   └── State management
└── Event Listeners
    ├── User interactions
    └── Navigation
```

### Backend Architecture

#### Flask Application Structure
```
backend/
├── app.py (Main application)
│   ├── Route definitions
│   ├── Error handlers
│   └── Initialization
├── database/
│   ├── models.py (SQLAlchemy models)
│   ├── db.py (Database utilities)
│   └── __init__.py
└── modules/
    ├── pose_estimation.py
    ├── body_measurement.py
    ├── recommendation_engine.py
    └── __init__.py
```

#### Request Flow
```
Client Request
    ↓
Flask Route Handler
    ↓
Input Validation
    ↓
Module Processing
    ├─ Pose Estimation (if image)
    ├─ Body Measurement (if from pose)
    └─ Recommendations (if querying)
    ↓
Database Query (if needed)
    ↓
Response Formatting
    ↓
Client Response (JSON)
```

### Data Flow

#### Body Analysis Flow
```
[Image Upload]
    ↓
[Load Image with OpenCV]
    ↓
[MediaPipe Pose Estimation] → 33 Landmarks
    ↓
[Extract Keypoints] → 17 Key body points
    ↓
[Calculate Pixel Distances]
    ↓
[Convert to CM using Height Reference]
    ↓
[Calculate 11 Measurements]
    ↓
[Classify Body Type]
    ↓
[Predict Clothing Size]
    ↓
[Return Results to Frontend]
```

#### Recommendation Flow
```
[Body Type + Preferences]
    ↓
[Query Recommendation Engine]
    ↓
[Apply Body Type Rules]
    ↓
[Filter by Price/Style]
    ↓
[Apply Color Theory]
    ↓
[Score Recommendations]
    ↓
[Sort by Score]
    ↓
[Return Top N Results]
```

## Technology Stack Details

### Backend Technologies

**Framework: Flask**
- Lightweight Python web framework
- Perfect for REST APIs
- Great documentation and community
- Easy to extend

**Image Processing: OpenCV**
- Professional-grade image processing
- Handles various formats
- High performance

**Pose Detection: MediaPipe**
- Real-time pose estimation
- 33 body landmarks
- Pre-trained models
- GPU acceleration support

**Database: SQLAlchemy**
- ORM for Python
- Database-agnostic
- Easy migrations
- Good relationships support

**Scientific Computing**
- NumPy: Numerical computations
- SciPy: Scientific algorithms
- Pandas: Data manipulation

### Frontend Technologies

**HTML5**
- Semantic markup
- Form elements
- File input handling

**CSS3**
- Flexbox layouts
- CSS Grid
- Responsive design
- Animation support

**Vanilla JavaScript**
- No external dependencies for core functionality
- Fetch API for HTTP requests
- DOM manipulation
- Event handling

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    user_id VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(100),
    body_type VARCHAR(50),
    measurements JSON,
    preferences JSON,
    created_at DATETIME,
    updated_at DATETIME
)
```

### Products Table
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    product_id VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    category VARCHAR(50),
    price FLOAT,
    style VARCHAR(100),
    colors JSON,
    sizes JSON,
    fit_notes TEXT,
    body_types_recommended JSON,
    url VARCHAR(500),
    created_at DATETIME
)
```

### Accessories Table
```sql
CREATE TABLE accessories (
    id INTEGER PRIMARY KEY,
    accessory_id VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    type VARCHAR(100),
    price FLOAT,
    colors JSON,
    styles JSON,
    skin_tones JSON,
    body_types JSON,
    url VARCHAR(500),
    created_at DATETIME
)
```

### Hairstyles Table
```sql
CREATE TABLE hairstyles (
    id INTEGER PRIMARY KEY,
    hairstyle_id VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    face_shapes JSON,
    hair_textures JSON,
    skin_tones JSON,
    body_types JSON,
    image_url VARCHAR(500),
    created_at DATETIME
)
```

## Algorithm Details

### Body Type Classification

**Input:** Bust, Waist, Hip, Shoulder Width

**Process:**
1. Calculate waist_hip_ratio = waist / hip
2. Calculate shoulder_hip_ratio = shoulder / hip
3. For each body type, check if ratios fall within ranges
4. Score based on closeness to ideal ranges
5. Return highest scoring type

**Output:** Body type with confidence score

### Measurement Calculation

**Input:** Pose landmarks from MediaPipe

**Process:**
1. Use head height as reference (~1/7.5 of body height)
2. Calculate pixels_per_cm ratio
3. Measure pixel distances between landmarks
4. Convert to centimeters using scale
5. Round to 1 decimal place

**Output:** 11 body measurements in cm

### Recommendation Scoring

**Input:** Body type, measurements, preferences

**Process:**
1. Look up recommendations for body type
2. Check compatibility with measurements
3. Score based on fit prediction
4. Apply style filters
5. Apply price filters
6. Sort by overall score

**Output:** Ranked list of recommendations

## Performance Considerations

### Image Processing
- Compress images before processing
- Use GPU acceleration if available
- Cache pose estimation results
- Limit image size to 50MB

### Database
- Use indexes on frequently queried columns
- Implement pagination for large result sets
- Cache common queries
- Use connection pooling

### API
- Request validation
- Rate limiting (future)
- Response compression
- Caching headers

### Frontend
- Lazy loading images
- Minimize API calls
- Use LocalStorage for preferences
- Debounce input handlers

## Security Considerations

**File Upload Security:**
- Validate file type (JPEG, PNG only)
- Limit file size (50MB max)
- Store in isolated directory
- Use secure random filenames

**Data Security:**
- No sensitive data in URLs
- Validate all input
- Sanitize database queries (ORM used)
- HTTPS in production

**API Security:**
- CORS configuration
- Input validation
- Error message sanitization
- Rate limiting (future)

## Scalability Plan

### Short Term (v1.1)
- Add caching layer (Redis)
- Implement pagination
- Use async/background jobs

### Medium Term (v1.2)
- Microservices architecture
- Message queue (Celery)
- Distributed database

### Long Term (v2.0)
- Cloud deployment (AWS/GCP)
- CDN for static files
- ML model optimization
- Real-time video processing

## Testing Strategy

### Unit Tests
- Test measurement calculations
- Test body type classification
- Test recommendation logic

### Integration Tests
- Test API endpoints
- Test database operations
- Test file processing

### E2E Tests
- Full workflow testing
- UI interaction testing
- API contract testing

## Deployment Architecture

### Development
```
Local Machine
├── Python virtual environment
├── SQLite database
├── Flask development server
└── Static file serving
```

### Production
```
Docker Container
├── Python environment
├── Gunicorn WSGI server
├── PostgreSQL database
└── Nginx reverse proxy
```

## Monitoring & Logging

**Logging:**
- Application logs
- API request/response logs
- Error logs
- Debug logs (development only)

**Monitoring:**
- API uptime
- Response times
- Error rates
- Database performance

## Documentation Structure

```
docs/
├── README.md (Overview)
├── QUICKSTART.md (Getting started)
├── API_DOCUMENTATION.md (API reference)
├── DEVELOPMENT.md (Dev guide)
├── ARCHITECTURE.md (This file)
└── TROUBLESHOOTING.md (Common issues)
```

---

**Last Updated:** March 2024
**Version:** 1.0
