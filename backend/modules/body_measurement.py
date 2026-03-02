import numpy as np
from typing import Dict, List, Tuple

class BodyMeasurement:
    """
    Calculates body measurements from pose data
    Classifies body types based on measurements
    """
    
    # Body type thresholds (ratios)
    BODY_TYPE_RULES = {
        'hourglass': {'waist_hip_ratio': (0.65, 0.75), 'shoulder_hip_ratio': (0.95, 1.05)},
        'pear': {'waist_hip_ratio': (0.65, 0.75), 'shoulder_hip_ratio': (0.85, 0.95)},
        'apple': {'waist_hip_ratio': (0.85, 1.0), 'shoulder_hip_ratio': (0.95, 1.05)},
        'rectangle': {'waist_hip_ratio': (0.85, 0.95), 'shoulder_hip_ratio': (0.95, 1.05)},
        'triangle': {'waist_hip_ratio': (0.65, 0.75), 'shoulder_hip_ratio': (1.05, 1.20)},
        'inverted_triangle': {'waist_hip_ratio': (0.75, 0.85), 'shoulder_hip_ratio': (1.05, 1.20)}
    }
    
    # Standard sizes database (in cm)
    SIZE_CHARTS = {
        'XS': {'bust': (80, 85), 'waist': (60, 65), 'hip': (85, 90)},
        'S': {'bust': (85, 90), 'waist': (65, 70), 'hip': (90, 95)},
        'M': {'bust': (90, 95), 'waist': (70, 75), 'hip': (95, 100)},
        'L': {'bust': (95, 100), 'waist': (75, 80), 'hip': (100, 105)},
        'XL': {'bust': (100, 105), 'waist': (80, 85), 'hip': (105, 110)},
        'XXL': {'bust': (105, 110), 'waist': (85, 90), 'hip': (110, 115)}
    }
    
    def __init__(self):
        pass
    
    def calculate_measurements(self, pose_data: Dict, height_cm: float) -> Dict:
        """
        Calculate body measurements from pose data
        Args:
            pose_data: Output from pose estimation
            height_cm: User's height in centimeters
        Returns:
            Dictionary with calculated measurements
        """
        try:
            keypoints = pose_data['keypoints']
            image_width = pose_data['image_width']
            image_height = pose_data['image_height']
            
            # Calculate pixel-to-cm conversion factor
            # Using head height as reference (approx 1/7.5 of body height)
            head_height_pixels = self._get_distance(
                keypoints['nose'],
                keypoints['left_shoulder']
            )
            pixels_per_cm = head_height_pixels / (height_cm / 7.5)
            
            measurements = {
                'height': height_cm,
                'bust': self._calculate_bust(keypoints, pixels_per_cm),
                'waist': self._calculate_waist(keypoints, pixels_per_cm),
                'hip': self._calculate_hip(keypoints, pixels_per_cm),
                'shoulder_width': self._calculate_shoulder_width(keypoints, pixels_per_cm),
                'arm_length': self._calculate_arm_length(keypoints, pixels_per_cm),
                'torso_length': self._calculate_torso_length(keypoints, pixels_per_cm),
                'leg_length': self._calculate_leg_length(keypoints, pixels_per_cm),
                'thigh_circumference': self._calculate_thigh_circumference(keypoints, pixels_per_cm),
                'calf_circumference': self._calculate_calf_circumference(keypoints, pixels_per_cm),
                'neck_size': self._calculate_neck_size(keypoints, pixels_per_cm),
                'pixels_per_cm': pixels_per_cm
            }
            
            return measurements
        
        except Exception as e:
            print(f"Error calculating measurements: {str(e)}")
            return {}
    
    def classify_body_type(self, measurements: Dict) -> Dict:
        """
        Classify body type based on measurements
        Args:
            measurements: Dictionary with body measurements
        Returns:
            Dictionary with body type classification and details
        """
        try:
            bust = measurements.get('bust', 0)
            waist = measurements.get('waist', 0)
            hip = measurements.get('hip', 0)
            shoulder = measurements.get('shoulder_width', 0)
            
            if waist == 0:
                return {'body_type': 'unknown', 'confidence': 0}
            
            waist_hip_ratio = waist / hip if hip != 0 else 0
            shoulder_hip_ratio = shoulder / hip if hip != 0 else 0
            
            # Score each body type
            scores = {}
            for body_type, rules in self.BODY_TYPE_RULES.items():
                waist_hip_ok = rules['waist_hip_ratio'][0] <= waist_hip_ratio <= rules['waist_hip_ratio'][1]
                shoulder_hip_ok = rules['shoulder_hip_ratio'][0] <= shoulder_hip_ratio <= rules['shoulder_hip_ratio'][1]
                
                if waist_hip_ok and shoulder_hip_ok:
                    scores[body_type] = 1.0
                else:
                    # Calculate how close to the ideal range
                    whp_dist = min(
                        abs(waist_hip_ratio - rules['waist_hip_ratio'][0]),
                        abs(waist_hip_ratio - rules['waist_hip_ratio'][1])
                    )
                    shp_dist = min(
                        abs(shoulder_hip_ratio - rules['shoulder_hip_ratio'][0]),
                        abs(shoulder_hip_ratio - rules['shoulder_hip_ratio'][1])
                    )
                    scores[body_type] = 1.0 - (whp_dist + shp_dist) / 2
            
            best_type = max(scores, key=scores.get)
            confidence = scores[best_type]
            
            return {
                'body_type': best_type,
                'confidence': confidence,
                'ratios': {
                    'waist_hip_ratio': round(waist_hip_ratio, 2),
                    'shoulder_hip_ratio': round(shoulder_hip_ratio, 2)
                },
                'all_scores': {k: round(v, 2) for k, v in scores.items()}
            }
        
        except Exception as e:
            print(f"Error classifying body type: {str(e)}")
            return {'body_type': 'unknown', 'confidence': 0}
    
    def predict_size(self, measurements: Dict) -> str:
        """
        Predict clothing size based on measurements
        Args:
            measurements: Dictionary with body measurements
        Returns:
            Predicted size (XS, S, M, L, XL, XXL)
        """
        try:
            bust = measurements.get('bust', 0)
            waist = measurements.get('waist', 0)
            hip = measurements.get('hip', 0)
            
            best_size = 'M'
            best_score = float('inf')
            
            for size, ranges in self.SIZE_CHARTS.items():
                bust_range = ranges['bust']
                waist_range = ranges['waist']
                hip_range = ranges['hip']
                
                # Calculate fit score (lower is better)
                bust_score = self._range_distance(bust, bust_range)
                waist_score = self._range_distance(waist, waist_range)
                hip_score = self._range_distance(hip, hip_range)
                
                total_score = bust_score + waist_score + hip_score
                
                if total_score < best_score:
                    best_score = total_score
                    best_size = size
            
            return best_size
        
        except Exception as e:
            print(f"Error predicting size: {str(e)}")
            return 'M'
    
    def get_size_fit_details(self, measurements: Dict, size: str) -> Dict:
        """
        Get detailed fit information for a specific size
        Args:
            measurements: User's measurements
            size: Clothing size
        Returns:
            Detailed fit analysis
        """
        try:
            ranges = self.SIZE_CHARTS.get(size, self.SIZE_CHARTS['M'])
            
            details = {
                'size': size,
                'bust_fit': self._evaluate_fit(measurements.get('bust', 0), ranges['bust']),
                'waist_fit': self._evaluate_fit(measurements.get('waist', 0), ranges['waist']),
                'hip_fit': self._evaluate_fit(measurements.get('hip', 0), ranges['hip']),
                'recommendations': []
            }
            
            # Add recommendations
            if details['bust_fit'] == 'tight':
                details['recommendations'].append('Bust may be tight; consider size up')
            elif details['bust_fit'] == 'loose':
                details['recommendations'].append('Bust will be loose; consider size down')
            
            if details['waist_fit'] == 'tight':
                details['recommendations'].append('Waist may be tight; consider size up')
            elif details['waist_fit'] == 'loose':
                details['recommendations'].append('Waist will be loose; consider size down')
            
            if details['hip_fit'] == 'tight':
                details['recommendations'].append('Hips may be tight; consider size up')
            elif details['hip_fit'] == 'loose':
                details['recommendations'].append('Hips will be loose; consider size down')
            
            return details
        
        except Exception as e:
            print(f"Error getting size fit details: {str(e)}")
            return {}
    
    # Private helper methods
    def _get_distance(self, point1: Dict, point2: Dict) -> float:
        """Calculate Euclidean distance between two points"""
        return np.sqrt((point1['x'] - point2['x'])**2 + (point1['y'] - point2['y'])**2)
    
    def _calculate_bust(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate bust measurement"""
        shoulder_dist = self._get_distance(
            keypoints['left_shoulder'],
            keypoints['right_shoulder']
        )
        # Approximate bust as ~1.2x shoulder width
        bust = (shoulder_dist / pixels_per_cm) * 1.2
        return round(bust, 1)
    
    def _calculate_waist(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate waist measurement"""
        hip_dist = self._get_distance(
            keypoints['left_hip'],
            keypoints['right_hip']
        )
        # Approximate waist as ~0.8x hip width
        waist = (hip_dist / pixels_per_cm) * 0.8
        return round(waist, 1)
    
    def _calculate_hip(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate hip measurement"""
        hip_dist = self._get_distance(
            keypoints['left_hip'],
            keypoints['right_hip']
        )
        # Approximate hip circumference
        hip = (hip_dist / pixels_per_cm) * 1.4
        return round(hip, 1)
    
    def _calculate_shoulder_width(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate shoulder width"""
        shoulder_dist = self._get_distance(
            keypoints['left_shoulder'],
            keypoints['right_shoulder']
        )
        return round(shoulder_dist / pixels_per_cm, 1)
    
    def _calculate_arm_length(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate arm length"""
        arm_length = self._get_distance(
            keypoints['left_shoulder'],
            keypoints['left_wrist']
        )
        return round(arm_length / pixels_per_cm, 1)
    
    def _calculate_torso_length(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate torso length"""
        torso_length = self._get_distance(
            keypoints['left_shoulder'],
            keypoints['left_hip']
        )
        return round(torso_length / pixels_per_cm, 1)
    
    def _calculate_leg_length(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate leg length"""
        leg_length = self._get_distance(
            keypoints['left_hip'],
            keypoints['left_ankle']
        )
        return round(leg_length / pixels_per_cm, 1)
    
    def _calculate_thigh_circumference(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate thigh circumference"""
        thigh_dist = self._get_distance(
            keypoints['left_hip'],
            keypoints['left_knee']
        )
        # Approximate circumference
        circumference = (thigh_dist / pixels_per_cm) * 1.3
        return round(circumference, 1)
    
    def _calculate_calf_circumference(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate calf circumference"""
        calf_dist = self._get_distance(
            keypoints['left_knee'],
            keypoints['left_ankle']
        )
        # Approximate circumference
        circumference = (calf_dist / pixels_per_cm) * 1.2
        return round(circumference, 1)
    
    def _calculate_neck_size(self, keypoints: Dict, pixels_per_cm: float) -> float:
        """Calculate neck size"""
        # Rough approximation from shoulder width
        shoulder_dist = self._get_distance(
            keypoints['left_shoulder'],
            keypoints['right_shoulder']
        )
        neck_size = (shoulder_dist / pixels_per_cm) * 0.15
        return round(neck_size, 1)
    
    def _range_distance(self, value: float, range_tuple: Tuple) -> float:
        """Calculate distance from a value to its target range"""
        min_val, max_val = range_tuple
        if min_val <= value <= max_val:
            return 0
        elif value < min_val:
            return min_val - value
        else:
            return value - max_val
    
    def _evaluate_fit(self, measurement: float, range_tuple: Tuple) -> str:
        """Evaluate how well a measurement fits in a range"""
        min_val, max_val = range_tuple
        
        if min_val <= measurement <= max_val:
            return 'perfect'
        elif measurement < min_val - 2:
            return 'loose'
        elif measurement < min_val:
            return 'slightly_loose'
        elif measurement > max_val + 2:
            return 'tight'
        else:
            return 'slightly_tight'
