# API Documentation - Fashion AR Assistant

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently, the API does not require authentication. Future versions will implement JWT-based authentication.

## Response Format
All responses are in JSON format with the following structure:
```json
{
    "success": true/false,
    "data": {...},
    "error": "error message if applicable",
    "timestamp": "ISO 8601 timestamp"
}
```

---

## Endpoints

### 1. Health Check

#### GET /health
Check if the API is running.

**Response:**
```json
{
    "status": "healthy",
    "timestamp": "2024-03-01T10:30:00.000Z"
}
```

**Status Code:** 200

---

### 2. Body Analysis

#### POST /analyze/body
Analyze body measurements from an image.

**Request:**
- **Content-Type:** `multipart/form-data`
- **Parameters:**
  - `image` (file, required): Image file (JPG, PNG)
  - `height` (integer, required): User height in centimeters (100-250)
  - `user_id` (string, optional): User identifier

**Example:**
```bash
curl -X POST http://localhost:5000/api/analyze/body \
  -F "image=@photo.jpg" \
  -F "height=170"
```

**Response:**
```json
{
    "success": true,
    "measurements": {
        "height": 170,
        "bust": 90.5,
        "waist": 70.2,
        "hip": 95.3,
        "shoulder_width": 38.0,
        "arm_length": 65.0,
        "torso_length": 55.0,
        "leg_length": 95.0,
        "thigh_circumference": 55.0,
        "calf_circumference": 35.0,
        "neck_size": 34.0,
        "pixels_per_cm": 2.5
    },
    "body_type": {
        "body_type": "hourglass",
        "confidence": 0.92,
        "ratios": {
            "waist_hip_ratio": 0.74,
            "shoulder_hip_ratio": 0.98
        },
        "all_scores": {
            "hourglass": 0.92,
            "pear": 0.65,
            "apple": 0.45,
            "rectangle": 0.50,
            "triangle": 0.30,
            "inverted_triangle": 0.35
        }
    },
    "pose_data": {...}
}
```

**Status Code:** 200

**Error Response:**
```json
{
    "error": "No image provided"
}
```

**Status Code:** 400

---

### 3. Dress Recommendations

#### POST /recommendations/dresses
Get dress recommendations based on body type and preferences.

**Request:**
- **Content-Type:** `application/json`
- **Body:**
  ```json
  {
      "body_type": "hourglass",
      "measurements": {
          "bust": 90,
          "waist": 70,
          "hip": 95
      },
      "price_range": [0, 10000],
      "style_preference": "casual",
      "size": "M"
  }
  ```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| body_type | string | Yes | One of: hourglass, pear, apple, rectangle, triangle, inverted_triangle |
| measurements | object | No | User measurements (bust, waist, hip) |
| price_range | array | No | [min_price, max_price] in INR |
| style_preference | string | No | 'casual' or 'formal' |
| size | string | No | XS, S, M, L, XL, XXL |

**Response:**
```json
{
    "success": true,
    "recommendations": [
        {
            "name": "Wrap Dress",
            "body_type": "hourglass",
            "style": "casual",
            "price_range": [2000, 5000],
            "recommended_size": "M",
            "benefits": [
                "Accentuates curves",
                "Defines waist"
            ],
            "fit_notes": "Ideal for hourglass body shape",
            "confidence_score": 0.95
        }
    ],
    "count": 3
}
```

**Status Code:** 200

---

### 4. Accessory Recommendations

#### POST /recommendations/accessories
Get accessory recommendations.

**Request:**
```json
{
    "body_type": "hourglass",
    "dress_style": "casual",
    "skin_tone": "medium",
    "color_palette": ["gold", "black"]
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| body_type | string | Yes | Body type classification |
| dress_style | string | No | Style of the chosen dress |
| skin_tone | string | No | 'fair', 'medium', or 'deep' |
| color_palette | array | No | Colors to complement |

**Response:**
```json
{
    "success": true,
    "recommendations": [
        {
            "type": "belts",
            "name": "Waist belts",
            "body_type": "hourglass",
            "style": "casual",
            "recommended_colors": ["jewel tones", "pastels"],
            "confidence_score": 0.85
        }
    ],
    "count": 10
}
```

**Status Code:** 200

---

### 5. Hairstyle Recommendations

#### POST /recommendations/hairstyle
Get hairstyle recommendations.

**Request:**
```json
{
    "body_type": "hourglass",
    "face_shape": "oval",
    "hair_texture": "straight",
    "skin_tone": "medium"
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| body_type | string | Yes | Body type |
| face_shape | string | No | oval, round, square, heart, rectangle, diamond |
| hair_texture | string | No | straight, wavy, curly, coily |
| skin_tone | string | No | fair, medium, deep |

**Response:**
```json
{
    "success": true,
    "recommendations": [
        {
            "name": "Waves",
            "face_shape": "oval",
            "body_type": "hourglass",
            "hair_texture": "straight",
            "recommended_colors": ["jewel tones"],
            "maintenance": "medium",
            "confidence_score": 0.80
        }
    ],
    "count": 5
}
```

**Status Code:** 200

---

### 6. Complete Outfit Recommendation

#### POST /recommendations/complete
Get a complete coordinated outfit.

**Request:**
```json
{
    "body_type": "hourglass",
    "measurements": {
        "bust": 90,
        "waist": 70,
        "hip": 95,
        "height": 170
    },
    "preferences": {
        "style": "casual",
        "price_range": [0, 10000],
        "skin_tone": "medium"
    },
    "facial_features": {
        "face_shape": "oval",
        "hair_texture": "straight"
    }
}
```

**Response:**
```json
{
    "success": true,
    "outfit": {
        "body_type": "hourglass",
        "dress": {...},
        "accessories": [...],
        "hairstyle": {...},
        "color_palette": ["jewel tones", "pastels"],
        "overall_confidence": 0.87
    }
}
```

**Status Code:** 200

---

### 7. Fit Prediction

#### POST /fit-prediction
Predict if an item will fit the user.

**Request:**
```json
{
    "user_measurements": {
        "bust": 90,
        "waist": 70,
        "hip": 95
    },
    "item_specs": {
        "bust_size": 90
    },
    "item_type": "dress"
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_measurements | object | Yes | User's body measurements |
| item_specs | object | Yes | Item specifications |
| item_type | string | No | dress, top, pant, etc. |

**Response:**
```json
{
    "success": true,
    "fit": "perfect",
    "confidence": 0.95,
    "details": {
        "user_bust": 90,
        "item_bust": 90,
        "difference": 0,
        "recommendation": "Size fits perfect"
    }
}
```

**Fit Values:**
- `perfect`: Exact or near-perfect fit
- `good`: Slightly loose or tight but still wearable
- `loose`: Item is bigger than user measurements
- `tight`: Item is smaller than user measurements

**Status Code:** 200

---

### 8. User Profile

#### GET /user/profile
Get user profile information.

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | User identifier |

**Example:**
```bash
curl http://localhost:5000/api/user/profile?user_id=user123
```

**Response:**
```json
{
    "success": true,
    "user": {
        "user_id": "user123",
        "name": "Jane Doe",
        "body_type": "hourglass",
        "measurements": {
            "bust": 90,
            "waist": 70,
            "hip": 95
        },
        "preferences": {
            "style": "casual",
            "price_range": [0, 10000]
        }
    }
}
```

**Status Code:** 200

---

#### POST /user/profile
Save or update user profile.

**Request:**
```json
{
    "user_id": "user123",
    "name": "Jane Doe",
    "body_type": "hourglass",
    "measurements": {
        "bust": 90,
        "waist": 70,
        "hip": 95
    },
    "preferences": {
        "style": "casual",
        "price_range": [0, 10000],
        "skin_tone": "medium"
    }
}
```

**Response:**
```json
{
    "success": true,
    "message": "Profile saved successfully"
}
```

**Status Code:** 200

---

## Error Handling

### Common Error Responses

**400 Bad Request**
```json
{
    "error": "No image provided"
}
```

**404 Not Found**
```json
{
    "error": "Endpoint not found"
}
```

**500 Server Error**
```json
{
    "error": "Server error"
}
```

### Error Codes
| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad request - invalid parameters |
| 404 | Endpoint not found |
| 500 | Server error |

---

## Rate Limiting
Currently not implemented. Future versions will include rate limiting based on IP address or API key.

---

## Pagination
Currently not implemented. All results are returned at once.

---

## Filtering
Currently supported through request parameters:
- `price_range`: Filter by price
- `style_preference`: Filter by style
- `body_type`: Filter by body type

---

## Sorting
Currently not implemented. Results are returned in default order.

---

## Examples

### Example 1: Complete Workflow

```bash
# Step 1: Analyze body
curl -X POST http://localhost:5000/api/analyze/body \
  -F "image=@selfie.jpg" \
  -F "height=165"

# Get response with measurements and body_type

# Step 2: Save profile
curl -X POST http://localhost:5000/api/user/profile \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "jane001",
    "name": "Jane Doe",
    "body_type": "pear",
    "measurements": {...}
  }'

# Step 3: Get recommendations
curl -X POST http://localhost:5000/api/recommendations/complete \
  -H "Content-Type: application/json" \
  -d '{
    "body_type": "pear",
    "measurements": {...},
    "preferences": {
      "style": "casual",
      "skin_tone": "medium"
    },
    "facial_features": {
      "face_shape": "oval"
    }
  }'
```

---

## Best Practices

1. **Always include required parameters** - Requests will fail without them
2. **Use proper Content-Type headers** - Specify `application/json` for JSON requests
3. **Handle errors gracefully** - Check response `success` field
4. **Cache responses** - Don't make repeated requests for same data
5. **Use reasonable file sizes** - Images should be under 50MB
6. **Validate user inputs** - Ensure height is 100-250 cm

---

## Webhooks
Not currently supported. Please check back for updates.

---

## Changelog

### Version 1.0 (Current)
- Initial release
- Body analysis and measurement
- Recommendation engine
- User profiles
- Fit prediction

### Planned Features (v1.1+)
- Virtual try-on
- Video analysis
- Real-time measurements
- ML-based fit prediction
- Integration with e-commerce platforms

---

## Support
For API issues or questions, check the documentation or consult the development guide.

---

**Last Updated:** March 2024
**API Version:** 1.0
