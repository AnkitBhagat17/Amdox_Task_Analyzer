"""
Text-based emotion detection using transformer models
"""

import numpy as np
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
import config


class TextEmotionDetector:
    """Detects emotions from text input using pre-trained models"""
    
    def __init__(self, model_name=None):
        self.model_name = model_name or config.TEXT_EMOTION_MODEL
        self.emotion_classifier = None
        self._load_model()
    
    def _load_model(self):
        """Load pre-trained emotion detection model"""
        try:
            # Use Hugging Face emotion detection model
            self.emotion_classifier = pipeline(
                "text-classification",
                model=self.model_name,
                return_all_scores=True
            )
        except Exception as e:
            print(f"Error loading model: {e}")
            # Fallback to a simpler approach if model fails to load
            self.emotion_classifier = None
    
    def detect_emotion(self, text):
        """
        Detect emotion from text
        Returns: (emotion, confidence, all_scores)
        """
        if not text or len(text.strip()) == 0:
            return "neutral", 0.5, {}
        
        try:
            if self.emotion_classifier:
                # Use transformer model
                results = self.emotion_classifier(text)[0]
                
                # Find highest scoring emotion
                top_emotion = max(results, key=lambda x: x['score'])
                
                # Create scores dictionary
                all_scores = {r['label']: r['score'] for r in results}
                
                return top_emotion['label'], top_emotion['score'], all_scores
            else:
                # Fallback: keyword-based emotion detection
                return self._keyword_based_detection(text)
        
        except Exception as e:
            print(f"Error in emotion detection: {e}")
            return "neutral", 0.5, {}
    
    def _keyword_based_detection(self, text):
        """
        Fallback keyword-based emotion detection
        """
        text = text.lower()
        
        # Define emotion keywords
        emotion_keywords = {
            "happy": ["happy", "joy", "great", "excellent", "wonderful", "excited", 
                     "pleased", "delighted", "fantastic", "amazing"],
            "sad": ["sad", "unhappy", "down", "depressed", "miserable", "blue", 
                   "sorrowful", "disappointed", "upset"],
            "angry": ["angry", "mad", "furious", "annoyed", "irritated", "frustrated",
                     "outraged", "enraged"],
            "fear": ["fear", "afraid", "scared", "terrified", "anxious", "worried",
                    "nervous", "frightened"],
            "stressed": ["stressed", "overwhelmed", "pressure", "burden", "overworked",
                        "exhausted", "tired", "burned out"],
            "anxious": ["anxious", "nervous", "worried", "uneasy", "concerned",
                       "apprehensive", "tense"],
            "neutral": ["okay", "fine", "normal", "alright", "average"]
        }
        
        # Count matches for each emotion
        emotion_scores = {}
        for emotion, keywords in emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text)
            emotion_scores[emotion] = score
        
        # Find dominant emotion
        if max(emotion_scores.values()) == 0:
            return "neutral", 0.5, emotion_scores
        
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        confidence = min(emotion_scores[dominant_emotion] / 5, 1.0)  # Normalize
        
        return dominant_emotion, confidence, emotion_scores
    
    def batch_detect(self, texts):
        """
        Detect emotions for multiple texts
        Returns list of (emotion, confidence) tuples
        """
        results = []
        for text in texts:
            emotion, confidence, _ = self.detect_emotion(text)
            results.append((emotion, confidence))
        return results
    
    def analyze_sentiment_trend(self, texts):
        """
        Analyze emotion trend across multiple texts
        """
        emotions = []
        confidences = []
        
        for text in texts:
            emotion, confidence, _ = self.detect_emotion(text)
            emotions.append(emotion)
            confidences.append(confidence)
        
        # Calculate statistics
        from collections import Counter
        emotion_counts = Counter(emotions)
        
        return {
            "emotions": emotions,
            "most_common": emotion_counts.most_common(3),
            "avg_confidence": np.mean(confidences),
            "total_analyzed": len(texts)
        }
