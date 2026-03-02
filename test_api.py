"""
Test script for Fashion AR Assistant APIs
This demonstrates how to use various endpoints
"""

import requests
import json
from typing import Dict

BASE_URL = "http://localhost:5000/api"

class FashionAPITester:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.headers = {"Content-Type": "application/json"}
    
    def health_check(self) -> Dict:
        """Test health endpoint"""
        print("\n🔍 Health Check...")
        try:
            response = requests.get(f"{self.base_url}/health")
            print(f"✓ Status: {response.status_code}")
            return response.json()
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_dress_recommendations(self) -> Dict:
        """Test dress recommendations endpoint"""
        print("\n👗 Testing Dress Recommendations...")
        
        payload = {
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
        
        try:
            response = requests.post(
                f"{self.base_url}/recommendations/dresses",
                headers=self.headers,
                json=payload
            )
            
            data = response.json()
            print(f"✓ Status: {response.status_code}")
            print(f"✓ Found {data.get('count', 0)} recommendations")
            
            if data.get('recommendations'):
                print(f"  - First recommendation: {data['recommendations'][0].get('name')}")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_accessory_recommendations(self) -> Dict:
        """Test accessory recommendations endpoint"""
        print("\n💍 Testing Accessory Recommendations...")
        
        payload = {
            "body_type": "hourglass",
            "dress_style": "casual",
            "skin_tone": "medium",
            "color_palette": ["gold", "black"]
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/recommendations/accessories",
                headers=self.headers,
                json=payload
            )
            
            data = response.json()
            print(f"✓ Status: {response.status_code}")
            print(f"✓ Found {data.get('count', 0)} recommendations")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_hairstyle_recommendations(self) -> Dict:
        """Test hairstyle recommendations endpoint"""
        print("\n💇 Testing Hairstyle Recommendations...")
        
        payload = {
            "body_type": "hourglass",
            "face_shape": "oval",
            "hair_texture": "straight",
            "skin_tone": "medium"
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/recommendations/hairstyle",
                headers=self.headers,
                json=payload
            )
            
            data = response.json()
            print(f"✓ Status: {response.status_code}")
            print(f"✓ Found {data.get('count', 0)} recommendations")
            
            if data.get('recommendations'):
                print(f"  - First recommendation: {data['recommendations'][0].get('name')}")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_fit_prediction(self) -> Dict:
        """Test fit prediction endpoint"""
        print("\n📏 Testing Fit Prediction...")
        
        payload = {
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
        
        try:
            response = requests.post(
                f"{self.base_url}/fit-prediction",
                headers=self.headers,
                json=payload
            )
            
            data = response.json()
            print(f"✓ Status: {response.status_code}")
            print(f"✓ Fit: {data.get('fit')}")
            print(f"✓ Confidence: {data.get('confidence')}")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_complete_outfit(self) -> Dict:
        """Test complete outfit recommendation"""
        print("\n👔 Testing Complete Outfit Recommendation...")
        
        payload = {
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
        
        try:
            response = requests.post(
                f"{self.base_url}/recommendations/complete",
                headers=self.headers,
                json=payload
            )
            
            data = response.json()
            print(f"✓ Status: {response.status_code}")
            
            if data.get('outfit'):
                outfit = data['outfit']
                if outfit.get('dress'):
                    print(f"  - Dress: {outfit['dress'].get('name')}")
                if outfit.get('hairstyle'):
                    print(f"  - Hairstyle: {outfit['hairstyle'].get('name')}")
                print(f"  - Overall Confidence: {outfit.get('overall_confidence')}")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def test_user_profile(self) -> Dict:
        """Test user profile save and retrieve"""
        print("\n👤 Testing User Profile...")
        
        user_id = "test_user_001"
        
        # Save profile
        save_payload = {
            "user_id": user_id,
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
        
        try:
            # Save
            save_response = requests.post(
                f"{self.base_url}/user/profile",
                headers=self.headers,
                json=save_payload
            )
            
            print(f"✓ Save Status: {save_response.status_code}")
            print(f"✓ Message: {save_response.json().get('message')}")
            
            # Retrieve
            get_response = requests.get(
                f"{self.base_url}/user/profile",
                params={"user_id": user_id}
            )
            
            data = get_response.json()
            print(f"✓ Retrieve Status: {get_response.status_code}")
            if data.get('user'):
                print(f"  - Name: {data['user'].get('name')}")
                print(f"  - Body Type: {data['user'].get('body_type')}")
            
            return data
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return {}
    
    def run_all_tests(self):
        """Run all tests"""
        print("=" * 50)
        print("🎯 Fashion AR Assistant - API Test Suite")
        print("=" * 50)
        
        results = {
            "health": self.health_check(),
            "dresses": self.test_dress_recommendations(),
            "accessories": self.test_accessory_recommendations(),
            "hairstyles": self.test_hairstyle_recommendations(),
            "fit": self.test_fit_prediction(),
            "outfit": self.test_complete_outfit(),
            "profile": self.test_user_profile()
        }
        
        print("\n" + "=" * 50)
        print("✅ Test Suite Completed")
        print("=" * 50)
        
        return results

if __name__ == "__main__":
    tester = FashionAPITester()
    results = tester.run_all_tests()
    
    print("\n📊 Test Summary:")
    successful = sum(1 for v in results.values() if v)
    print(f"  ✓ Successful: {successful}/{len(results)}")
