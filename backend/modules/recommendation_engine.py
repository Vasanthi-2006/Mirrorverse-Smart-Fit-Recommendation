import numpy as np
from typing import Dict, List, Tuple
import json

class RecommendationEngine:
    """
    Generates personalized fashion recommendations based on:
    - Body type and measurements
    - Personal preferences and history
    - Facial features and skin tone
    - Style and budget constraints
    """
    
    # Dress recommendations database
    DRESS_DATABASE = {
        'hourglass': {
            'casual': [
                {'name': 'Wrap Dress', 'price_range': (2000, 5000), 'benefits': ['Accentuates curves', 'Defines waist']},
                {'name': 'Fit and Flare Dress', 'price_range': (2500, 6000), 'benefits': ['Shows off waist', 'Flattering silhouette']},
                {'name': 'Bodycon Dress', 'price_range': (1500, 4000), 'benefits': ['Emphasizes shape', 'Modern look']}
            ],
            'formal': [
                {'name': 'Sheath Dress', 'price_range': (5000, 15000), 'benefits': ['Elegant', 'Defines waist']},
                {'name': 'Mermaid Dress', 'price_range': (6000, 20000), 'benefits': ['Glamorous', 'Cinches waist']},
                {'name': 'Ball Gown', 'price_range': (8000, 30000), 'benefits': ['Statement piece', 'Shows off waist']}
            ]
        },
        'pear': {
            'casual': [
                {'name': 'A-Line Dress', 'price_range': (2000, 5000), 'benefits': ['Balances proportions', 'Hides hips']},
                {'name': 'Flared Skirt Dress', 'price_range': (2500, 6000), 'benefits': ['Flatters pear shape', 'Comfortable']},
                {'name': 'Maxi Dress', 'price_range': (2500, 7000), 'benefits': ['Elegant', 'Elongates figure']}
            ],
            'formal': [
                {'name': 'A-Line Formal', 'price_range': (5000, 15000), 'benefits': ['Classic', 'Flattering']},
                {'name': 'Ball Gown', 'price_range': (8000, 25000), 'benefits': ['Statement', 'Balances hips']},
                {'name': 'Asymmetrical Dress', 'price_range': (6000, 18000), 'benefits': ['Unique', 'Flattering']}
            ]
        },
        'apple': {
            'casual': [
                {'name': 'Empire Waist Dress', 'price_range': (2000, 5000), 'benefits': ['Hides belly', 'Comfortable']},
                {'name': 'Wrap Dress', 'price_range': (2500, 6000), 'benefits': ['Slimming', 'Defines waist']},
                {'name': 'Shirt Dress', 'price_range': (2000, 4500), 'benefits': ['Casual', 'Hides midsection']}
            ],
            'formal': [
                {'name': 'Empire Waist Formal', 'price_range': (5000, 15000), 'benefits': ['Elegant', 'Flattering']},
                {'name': 'Layered Dress', 'price_range': (6000, 16000), 'benefits': ['Sophisticated', 'Hides waist']},
                {'name': 'Angled Dress', 'price_range': (5500, 14000), 'benefits': ['Slimming', 'Modern']}
            ]
        },
        'rectangle': {
            'casual': [
                {'name': 'Peplum Dress', 'price_range': (2000, 5000), 'benefits': ['Creates curves', 'Fun']},
                {'name': 'Belted Dress', 'price_range': (2500, 6000), 'benefits': ['Defines waist', 'Structured']},
                {'name': 'Ruched Dress', 'price_range': (2000, 5000), 'benefits': ['Adds dimension', 'Flattering']}
            ],
            'formal': [
                {'name': 'Peplum Formal', 'price_range': (5000, 15000), 'benefits': ['Creates shape', 'Modern']},
                {'name': 'Belted Formal', 'price_range': (6000, 18000), 'benefits': ['Elegant', 'Adds curves']},
                {'name': 'Ruched Formal', 'price_range': (5500, 16000), 'benefits': ['Sophisticated', 'Flattering']}
            ]
        },
        'triangle': {
            'casual': [
                {'name': 'Off-Shoulder Dress', 'price_range': (2000, 5000), 'benefits': ['Broadens shoulders', 'Trendy']},
                {'name': 'Flutter Sleeve Dress', 'price_range': (2500, 6000), 'benefits': ['Adds volume', 'Feminine']},
                {'name': 'Graphic Top Dress', 'price_range': (1500, 4000), 'benefits': ['Draws attention up', 'Fun']}
            ],
            'formal': [
                {'name': 'Off-Shoulder Formal', 'price_range': (5000, 15000), 'benefits': ['Elegant', 'Emphasizes shoulders']},
                {'name': 'Bell Sleeve Formal', 'price_range': (6000, 18000), 'benefits': ['Sophisticated', 'Adds volume']},
                {'name': 'Jeweled Top Formal', 'price_range': (7000, 20000), 'benefits': ['Glamorous', 'Draws attention up']}
            ]
        },
        'inverted_triangle': {
            'casual': [
                {'name': 'Flared Dress', 'price_range': (2000, 5000), 'benefits': ['Balances hips', 'Comfortable']},
                {'name': 'A-Line Dress', 'price_range': (2500, 6000), 'benefits': ['Flatters', 'Elegant']},
                {'name': 'Maxi Dress', 'price_range': (2500, 7000), 'benefits': ['Elongates', 'Flattering']}
            ],
            'formal': [
                {'name': 'Flared Formal', 'price_range': (5000, 15000), 'benefits': ['Balances', 'Elegant']},
                {'name': 'A-Line Formal', 'price_range': (6000, 18000), 'benefits': ['Classic', 'Flattering']},
                {'name': 'Mermaid Formal', 'price_range': (7000, 22000), 'benefits': ['Glamorous', 'Statement']}
            ]
        }
    }
    
    # Accessory recommendations
    ACCESSORY_DATABASE = {
        'hourglass': {
            'belts': ['Waist belts', 'Chain belts', 'Corset belts'],
            'shoes': ['Heels', 'Pumps', 'Strappy sandals'],
            'bags': ['Crossbody bags', 'Tote bags', 'Clutches'],
            'jewelry': ['Statement necklaces', 'Bracelets', 'Rings']
        },
        'pear': {
            'belts': ['Hip belts', 'Statement belts'],
            'shoes': ['Flats', 'Wedges', 'Loafers'],
            'bags': ['Shoulder bags', 'Tote bags'],
            'jewelry': ['Drop earrings', 'Shoulder dusters', 'Anklets']
        },
        'apple': {
            'belts': ['Loose belts', 'Draped belts'],
            'shoes': ['Comfortable flats', 'Ballet flats', 'Sneakers'],
            'bags': ['Hobo bags', 'Satchels', 'Backpacks'],
            'jewelry': ['Pendant necklaces', 'Gemstone rings', 'Bracelets']
        },
        'rectangle': {
            'belts': ['All types work'],
            'shoes': ['Varied styles', 'Platform shoes', 'Ankle boots'],
            'bags': ['All shapes work well'],
            'jewelry': ['Mixed metals', 'Geometric jewelry', 'Statement pieces']
        },
        'triangle': {
            'belts': ['Shoulder details'],
            'shoes': ['Bold shoes', 'Statement heels'],
            'bags': ['Large structured bags'],
            'jewelry': ['Shoulder dusters', 'Chandelier earrings', 'Statement collars']
        },
        'inverted_triangle': {
            'belts': ['Hip-level belts'],
            'shoes': ['Interesting bottoms', 'Ankle straps'],
            'bags': ['Bottom-heavy bags', 'Hip bags'],
            'jewelry': ['Layered necklaces', 'Waist-level jewelry']
        }
    }
    
    # Color recommendations by skin tone
    COLOR_PALETTE = {
        'fair': ['Jewel tones', 'Pastels', 'Reds', 'Deep purples', 'Cool colors'],
        'medium': ['Earth tones', 'Warm colors', 'Oranges', 'Golds', 'Teals'],
        'deep': ['Bold colors', 'Jewel tones', 'Warm metallics', 'Deep reds', 'Vibrant hues']
    }
    
    # Hairstyles recommendations
    HAIRSTYLE_DATABASE = {
        'oval': {
            'all': ['Straight hair', 'Waves', 'Layers', 'Bob cut', 'Long and flowing']
        },
        'round': {
            'all': ['Volume at crown', 'Longer layers', 'Side-swept bangs', 'Updo styles']
        },
        'square': {
            'all': ['Soft waves', 'Side part', 'Rounded layers', 'Feminine cuts']
        },
        'heart': {
            'all': ['Layered cuts', 'Side-swept', 'Shoulder-length', 'Highlights']
        },
        'rectangle': {
            'all': ['Curls and waves', 'Bangs', 'Side volume', 'Textured cuts']
        },
        'diamond': {
            'all': ['Center part', 'Volume at sides', 'Chin-length', 'Textured layers']
        }
    }
    
    def __init__(self):
        self.user_history = {}
    
    def recommend_dresses(self, body_type: str, measurements: Dict, 
                         price_range: Tuple = (0, 10000), style: str = 'casual',
                         size: str = 'M') -> List[Dict]:
        """
        Recommend dresses based on body type and preferences
        Args:
            body_type: User's body type classification
            measurements: User's measurements
            price_range: Min-max price preference
            style: 'casual' or 'formal'
            size: Clothing size
        Returns:
            List of dress recommendations
        """
        try:
            recommendations = []
            
            # Get dresses for this body type and style
            dresses = self.DRESS_DATABASE.get(body_type, {}).get(style, [])
            
            for dress in dresses:
                price = dress['price_range']
                
                # Check if price is within range
                if price[0] <= price_range[1] and price[1] >= price_range[0]:
                    recommendations.append({
                        'name': dress['name'],
                        'body_type': body_type,
                        'style': style,
                        'price_range': price,
                        'recommended_size': size,
                        'benefits': dress['benefits'],
                        'fit_notes': f"Ideal for {body_type} body shape",
                        'confidence_score': 0.95
                    })
            
            return recommendations
        
        except Exception as e:
            print(f"Error recommending dresses: {str(e)}")
            return []
    
    def recommend_accessories(self, body_type: str, dress_style: str = 'casual',
                             skin_tone: str = 'medium', color_palette: List = None) -> List[Dict]:
        """
        Recommend accessories based on body type and style
        Args:
            body_type: User's body type
            dress_style: Style of the chosen dress
            skin_tone: User's skin tone
            color_palette: Colors to complement
        Returns:
            List of accessory recommendations
        """
        try:
            recommendations = []
            
            accessories = self.ACCESSORY_DATABASE.get(body_type, {})
            colors = self.COLOR_PALETTE.get(skin_tone, self.COLOR_PALETTE['medium'])
            
            for category, items in accessories.items():
                for item in items:
                    recommendations.append({
                        'type': category,
                        'name': item,
                        'body_type': body_type,
                        'style': dress_style,
                        'recommended_colors': colors,
                        'confidence_score': 0.85
                    })
            
            return recommendations[:10]  # Return top 10
        
        except Exception as e:
            print(f"Error recommending accessories: {str(e)}")
            return []
    
    def recommend_hairstyles(self, body_type: str, face_shape: str = 'oval',
                            hair_texture: str = 'straight', skin_tone: str = 'medium') -> List[Dict]:
        """
        Recommend hairstyles based on facial features and body type
        Args:
            body_type: User's body type
            face_shape: Shape of user's face
            hair_texture: User's natural hair texture
            skin_tone: User's skin tone
        Returns:
            List of hairstyle recommendations
        """
        try:
            recommendations = []
            
            hairstyles = self.HAIRSTYLE_DATABASE.get(face_shape, {}).get('all', [])
            colors = self.COLOR_PALETTE.get(skin_tone, self.COLOR_PALETTE['medium'])
            
            for hairstyle in hairstyles:
                recommendations.append({
                    'name': hairstyle,
                    'face_shape': face_shape,
                    'body_type': body_type,
                    'hair_texture': hair_texture,
                    'recommended_colors': colors,
                    'maintenance': self._get_maintenance_level(hairstyle),
                    'confidence_score': 0.80
                })
            
            return recommendations
        
        except Exception as e:
            print(f"Error recommending hairstyles: {str(e)}")
            return []
    
    def get_complete_outfit(self, body_type: str, measurements: Dict = None,
                           preferences: Dict = None, facial_features: Dict = None) -> Dict:
        """
        Get a complete coordinated outfit recommendation
        Args:
            body_type: User's body type
            measurements: User's measurements
            preferences: User's style preferences
            facial_features: Facial features for hairstyle
        Returns:
            Complete outfit with dress, accessories, hairstyle
        """
        try:
            if preferences is None:
                preferences = {}
            if facial_features is None:
                facial_features = {}
            
            style = preferences.get('style', 'casual')
            price_range = preferences.get('price_range', (0, 10000))
            skin_tone = preferences.get('skin_tone', 'medium')
            face_shape = facial_features.get('face_shape', 'oval')
            hair_texture = facial_features.get('hair_texture', 'straight')
            
            outfit = {
                'body_type': body_type,
                'dress': self.recommend_dresses(body_type, measurements or {}, 
                                               price_range, style)[0] if self.recommend_dresses(body_type, measurements or {}, price_range, style) else {},
                'accessories': self.recommend_accessories(body_type, style, skin_tone),
                'hairstyle': self.recommend_hairstyles(body_type, face_shape, hair_texture, skin_tone)[0] if self.recommend_hairstyles(body_type, face_shape, hair_texture, skin_tone) else {},
                'color_palette': self.COLOR_PALETTE.get(skin_tone, self.COLOR_PALETTE['medium']),
                'overall_confidence': 0.87
            }
            
            return outfit
        
        except Exception as e:
            print(f"Error getting complete outfit: {str(e)}")
            return {}
    
    def predict_fit(self, user_measurements: Dict, item_specs: Dict, item_type: str = 'dress') -> Dict:
        """
        Predict if an item will fit the user
        Args:
            user_measurements: User's body measurements
            item_specs: Item specifications (size, fit, etc.)
            item_type: Type of item (dress, top, pant, etc.)
        Returns:
            Fit prediction with confidence
        """
        try:
            fits = {
                'tight': 0.0,
                'good': 0.5,
                'perfect': 1.0,
                'loose': 0.0
            }
            
            # Simple fit prediction based on measurements
            user_bust = user_measurements.get('bust', 0)
            item_bust = item_specs.get('bust_size', 0)
            
            if item_bust == 0:
                return {'fit': 'unknown', 'confidence': 0, 'details': {}}
            
            diff = abs(user_bust - item_bust)
            
            if diff < 2:
                fit = 'perfect'
                confidence = 0.95
            elif diff < 4:
                fit = 'good'
                confidence = 0.85
            elif diff < 6:
                fit = 'tight' if user_bust > item_bust else 'loose'
                confidence = 0.70
            else:
                fit = 'tight' if user_bust > item_bust else 'loose'
                confidence = 0.50
            
            return {
                'fit': fit,
                'confidence': confidence,
                'details': {
                    'user_bust': user_bust,
                    'item_bust': item_bust,
                    'difference': diff,
                    'recommendation': f"Size fits {fit}"
                }
            }
        
        except Exception as e:
            print(f"Error predicting fit: {str(e)}")
            return {'fit': 'unknown', 'confidence': 0, 'details': {}}
    
    # Private helper methods
    def _get_maintenance_level(self, hairstyle: str) -> str:
        """Determine maintenance level for a hairstyle"""
        high_maintenance = ['updo', 'braids', 'curls', 'waves', 'layers']
        low_maintenance = ['straight', 'bob', 'pixie']
        
        low = any(word in hairstyle.lower() for word in low_maintenance)
        high = any(word in hairstyle.lower() for word in high_maintenance)
        
        if high:
            return 'high'
        elif low:
            return 'low'
        else:
            return 'medium'
