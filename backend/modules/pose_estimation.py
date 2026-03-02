import cv2
import mediapipe as mp
import numpy as np
from typing import Dict, List, Tuple, Optional

class PoseEstimator:
    """
    Performs real-time pose estimation using MediaPipe
    Detects keypoints for body measurement calculation
    """
    
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Define keypoint indices for easy access
        self.keypoints = {
            'nose': self.mp_pose.PoseLandmark.NOSE.value,
            'left_eye': self.mp_pose.PoseLandmark.LEFT_EYE.value,
            'right_eye': self.mp_pose.PoseLandmark.RIGHT_EYE.value,
            'left_ear': self.mp_pose.PoseLandmark.LEFT_EAR.value,
            'right_ear': self.mp_pose.PoseLandmark.RIGHT_EAR.value,
            'left_shoulder': self.mp_pose.PoseLandmark.LEFT_SHOULDER.value,
            'right_shoulder': self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value,
            'left_elbow': self.mp_pose.PoseLandmark.LEFT_ELBOW.value,
            'right_elbow': self.mp_pose.PoseLandmark.RIGHT_ELBOW.value,
            'left_wrist': self.mp_pose.PoseLandmark.LEFT_WRIST.value,
            'right_wrist': self.mp_pose.PoseLandmark.RIGHT_WRIST.value,
            'left_hip': self.mp_pose.PoseLandmark.LEFT_HIP.value,
            'right_hip': self.mp_pose.PoseLandmark.RIGHT_HIP.value,
            'left_knee': self.mp_pose.PoseLandmark.LEFT_KNEE.value,
            'right_knee': self.mp_pose.PoseLandmark.RIGHT_KNEE.value,
            'left_ankle': self.mp_pose.PoseLandmark.LEFT_ANKLE.value,
            'right_ankle': self.mp_pose.PoseLandmark.RIGHT_ANKLE.value
        }
    
    def estimate_pose(self, image_path: str) -> Optional[Dict]:
        """
        Estimate pose from an image
        Args:
            image_path: Path to the image file
        Returns:
            Dictionary containing keypoints and their coordinates
        """
        try:
            image = cv2.imread(image_path)
            if image is None:
                return None
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            height, width, _ = image.shape
            
            results = self.pose.process(image_rgb)
            
            if not results.pose_landmarks:
                return None
            
            pose_data = {
                'landmarks': [],
                'image_width': width,
                'image_height': height,
                'keypoints': {}
            }
            
            # Extract landmarks
            for idx, landmark in enumerate(results.pose_landmarks.landmark):
                x = landmark.x * width
                y = landmark.y * height
                z = landmark.z
                confidence = landmark.visibility
                
                pose_data['landmarks'].append({
                    'index': idx,
                    'x': x,
                    'y': y,
                    'z': z,
                    'confidence': confidence
                })
            
            # Extract keypoints
            for name, idx in self.keypoints.items():
                landmark = results.pose_landmarks.landmark[idx]
                pose_data['keypoints'][name] = {
                    'x': landmark.x * width,
                    'y': landmark.y * height,
                    'z': landmark.z,
                    'confidence': landmark.visibility
                }
            
            return pose_data
        
        except Exception as e:
            print(f"Error in pose estimation: {str(e)}")
            return None
    
    def estimate_pose_from_array(self, image_array: np.ndarray) -> Optional[Dict]:
        """
        Estimate pose from a numpy array (for video frames)
        Args:
            image_array: Image as numpy array
        Returns:
            Dictionary containing keypoints and their coordinates
        """
        try:
            if image_array is None or len(image_array.shape) < 2:
                return None
            
            image_rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
            height, width = image_rgb.shape[:2]
            
            results = self.pose.process(image_rgb)
            
            if not results.pose_landmarks:
                return None
            
            pose_data = {
                'landmarks': [],
                'image_width': width,
                'image_height': height,
                'keypoints': {}
            }
            
            # Extract landmarks
            for idx, landmark in enumerate(results.pose_landmarks.landmark):
                x = landmark.x * width
                y = landmark.y * height
                z = landmark.z
                confidence = landmark.visibility
                
                pose_data['landmarks'].append({
                    'index': idx,
                    'x': x,
                    'y': y,
                    'z': z,
                    'confidence': confidence
                })
            
            # Extract keypoints
            for name, idx in self.keypoints.items():
                landmark = results.pose_landmarks.landmark[idx]
                pose_data['keypoints'][name] = {
                    'x': landmark.x * width,
                    'y': landmark.y * height,
                    'z': landmark.z,
                    'confidence': landmark.visibility
                }
            
            return pose_data
        
        except Exception as e:
            print(f"Error in pose estimation from array: {str(e)}")
            return None
    
    def draw_pose_on_image(self, image_path: str, output_path: str) -> bool:
        """
        Draw pose landmarks on the image
        Args:
            image_path: Path to input image
            output_path: Path to save annotated image
        Returns:
            True if successful
        """
        try:
            image = cv2.imread(image_path)
            if image is None:
                return False
            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = self.pose.process(image_rgb)
            
            if not results.pose_landmarks:
                return False
            
            # Draw landmarks on image
            annotated_image = image.copy()
            self.mp_drawing.draw_landmarks(
                annotated_image,
                results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS,
                self.mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=1),
                self.mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2)
            )
            
            cv2.imwrite(output_path, annotated_image)
            return True
        
        except Exception as e:
            print(f"Error drawing pose: {str(e)}")
            return False
    
    def get_distance(self, point1: Dict, point2: Dict) -> float:
        """
        Calculate Euclidean distance between two points
        Args:
            point1, point2: Points with x, y coordinates
        Returns:
            Distance in pixels
        """
        return np.sqrt((point1['x'] - point2['x'])**2 + (point1['y'] - point2['y'])**2)
    
    def get_angle(self, point1: Dict, point2: Dict, point3: Dict) -> float:
        """
        Calculate angle between three points
        Args:
            point1, point2 (vertex), point3: Points defining the angle
        Returns:
            Angle in degrees
        """
        v1 = np.array([point1['x'] - point2['x'], point1['y'] - point2['y']])
        v2 = np.array([point3['x'] - point2['x'], point3['y'] - point2['y']])
        
        cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-6)
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angle = np.arccos(cos_angle)
        
        return np.degrees(angle)
