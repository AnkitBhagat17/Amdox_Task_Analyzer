"""
Machine Learning models for emotion detection and task recommendation
"""

from .emotion_detector import TextEmotionDetector
from .face_emotion_detector import FaceEmotionDetector
from .task_recommender import TaskRecommender

__all__ = ['TextEmotionDetector', 'FaceEmotionDetector', 'TaskRecommender']
