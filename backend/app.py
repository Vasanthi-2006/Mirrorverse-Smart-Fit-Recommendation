from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import datetime
import json

# Load environment variables
load_dotenv()

# Import modules
from modules.pose_estimation import PoseEstimator
from modules.body_measurement import BodyMeasurement
from modules.recommendation_engine import RecommendationEngine
from database.db import init_db, User, Product
from database.models import db

# Initialize Flask app
app = Flask(
    __name__,
    static_folder='../frontend',
    static_url_path='',
    template_folder='../frontend'
)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fashion_assistant.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

# Initialize database
db.init_app(app)

# Initialize modules
pose_estimator = PoseEstimator()
body_measurement = BodyMeasurement()
recommendation_engine = RecommendationEngine()

@app.before_request
def before_request():
    """Initialize database tables"""
    with app.app_context():
        db.create_all()

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Serve the home page"""
    return send_from_directory('../frontend', 'home.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, HTML pages, etc.)"""
    return send_from_directory('../frontend', filename)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/api/analyze/body', methods=['POST'])
def analyze_body():
    """
    Analyze body measurements from image
    Expects: image file in request.files['image']
    Returns: Body measurements and analysis
    """
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        user_id = request.form.get('user_id', 'anonymous')
        height = float(request.form.get('height', 170))  # cm
        
        # Save temporary file
        temp_path = f'temp_{user_id}_{datetime.now().timestamp()}.jpg'
        file.save(temp_path)
        
        # Perform pose estimation
        pose_data = pose_estimator.estimate_pose(temp_path)
        
        if pose_data is None:
            os.remove(temp_path)
            return jsonify({'error': 'Could not detect pose in image'}), 400
        
        # Calculate body measurements
        measurements = body_measurement.calculate_measurements(pose_data, height)
        
        # Determine body type
        body_type = body_measurement.classify_body_type(measurements)
        
        # Clean up
        os.remove(temp_path)
        
        return jsonify({
            'success': True,
            'measurements': measurements,
            'body_type': body_type,
            'pose_data': pose_data
        }), 200
    
    except Exception as e:
        print(f"Error in analyze_body: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/dresses', methods=['POST'])
def get_dress_recommendations():
    """
    Get dress recommendations based on body type and preferences
    Expects: body_type, price_range, style_preference, size
    Returns: List of recommended dresses
    """
    try:
        data = request.get_json()
        
        body_type = data.get('body_type')
        price_range = data.get('price_range', (0, 10000))
        style_preference = data.get('style_preference', 'casual')
        size = data.get('size', 'M')
        measurements = data.get('measurements', {})
        
        # Get recommendations
        dress_recs = recommendation_engine.recommend_dresses(
            body_type=body_type,
            measurements=measurements,
            price_range=price_range,
            style=style_preference,
            size=size
        )
        
        return jsonify({
            'success': True,
            'recommendations': dress_recs,
            'count': len(dress_recs)
        }), 200
    
    except Exception as e:
        print(f"Error in get_dress_recommendations: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/accessories', methods=['POST'])
def get_accessory_recommendations():
    """
    Get accessory recommendations
    Expects: body_type, dress_style, skin_tone
    Returns: List of recommended accessories
    """
    try:
        data = request.get_json()
        
        body_type = data.get('body_type')
        dress_style = data.get('dress_style')
        skin_tone = data.get('skin_tone', 'medium')
        color_palette = data.get('color_palette', [])
        
        # Get recommendations
        accessory_recs = recommendation_engine.recommend_accessories(
            body_type=body_type,
            dress_style=dress_style,
            skin_tone=skin_tone,
            color_palette=color_palette
        )
        
        return jsonify({
            'success': True,
            'recommendations': accessory_recs,
            'count': len(accessory_recs)
        }), 200
    
    except Exception as e:
        print(f"Error in get_accessory_recommendations: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/hairstyle', methods=['POST'])
def get_hairstyle_recommendations():
    """
    Get hairstyle recommendations
    Expects: body_type, face_shape, hair_texture, skin_tone
    Returns: List of recommended hairstyles
    """
    try:
        data = request.get_json()
        
        body_type = data.get('body_type')
        face_shape = data.get('face_shape', 'oval')
        hair_texture = data.get('hair_texture', 'straight')
        skin_tone = data.get('skin_tone', 'medium')
        
        # Get recommendations
        hairstyle_recs = recommendation_engine.recommend_hairstyles(
            body_type=body_type,
            face_shape=face_shape,
            hair_texture=hair_texture,
            skin_tone=skin_tone
        )
        
        return jsonify({
            'success': True,
            'recommendations': hairstyle_recs,
            'count': len(hairstyle_recs)
        }), 200
    
    except Exception as e:
        print(f"Error in get_hairstyle_recommendations: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/complete', methods=['POST'])
def get_complete_outfit():
    """
    Get complete outfit recommendation
    Combines dresses, accessories, and hairstyles
    """
    try:
        data = request.get_json()
        
        body_type = data.get('body_type')
        measurements = data.get('measurements', {})
        preferences = data.get('preferences', {})
        facial_features = data.get('facial_features', {})
        
        # Get all recommendations
        outfit = recommendation_engine.get_complete_outfit(
            body_type=body_type,
            measurements=measurements,
            preferences=preferences,
            facial_features=facial_features
        )
        
        return jsonify({
            'success': True,
            'outfit': outfit
        }), 200
    
    except Exception as e:
        print(f"Error in get_complete_outfit: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/user/profile', methods=['GET', 'POST'])
def user_profile():
    """Get or save user profile"""
    try:
        if request.method == 'POST':
            data = request.get_json()
            user_id = data.get('user_id')
            
            # Create or update user
            user = User.query.filter_by(user_id=user_id).first()
            if not user:
                user = User(
                    user_id=user_id,
                    name=data.get('name'),
                    body_type=data.get('body_type'),
                    measurements=json.dumps(data.get('measurements', {})),
                    preferences=json.dumps(data.get('preferences', {}))
                )
                db.session.add(user)
            else:
                user.name = data.get('name', user.name)
                user.body_type = data.get('body_type', user.body_type)
                user.measurements = json.dumps(data.get('measurements', {}))
                user.preferences = json.dumps(data.get('preferences', {}))
            
            db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'Profile saved successfully'
            }), 200
        
        else:  # GET
            user_id = request.args.get('user_id')
            user = User.query.filter_by(user_id=user_id).first()
            
            if not user:
                return jsonify({'error': 'User not found'}), 404
            
            return jsonify({
                'success': True,
                'user': {
                    'user_id': user.user_id,
                    'name': user.name,
                    'body_type': user.body_type,
                    'measurements': json.loads(user.measurements),
                    'preferences': json.loads(user.preferences)
                }
            }), 200
    
    except Exception as e:
        print(f"Error in user_profile: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/fit-prediction', methods=['POST'])
def predict_fit():
    """
    Predict if an item will fit the user
    Expects: user_measurements, item_specs
    Returns: Fit prediction (perfect, good, moderate, poor)
    """
    try:
        data = request.get_json()
        
        user_measurements = data.get('user_measurements', {})
        item_specs = data.get('item_specs', {})
        item_type = data.get('item_type', 'dress')
        
        fit_prediction = recommendation_engine.predict_fit(
            user_measurements=user_measurements,
            item_specs=item_specs,
            item_type=item_type
        )
        
        return jsonify({
            'success': True,
            'fit': fit_prediction['fit'],
            'confidence': fit_prediction['confidence'],
            'details': fit_prediction.get('details', {})
        }), 200
    
    except Exception as e:
        print(f"Error in predict_fit: {str(e)}")
        return jsonify({'error': str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
