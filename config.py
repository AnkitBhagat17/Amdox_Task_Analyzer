"""
Configuration file for Amdox Task Optimizer
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Data directories
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
ASSETS_DIR = BASE_DIR / "assets"

# Database
DATABASE_PATH = DATA_DIR / "emotion_history.db"

# Task dataset
TASKS_DATASET_PATH = DATA_DIR / "tasks_dataset.json"

# Emotion categories
EMOTIONS = [
    "happy",
    "sad",
    "angry",
    "fear",
    "neutral",
    "surprise",
    "disgust",
    "stressed",
    "anxious",
    "excited"
]

# Stress threshold (percentage)
STRESS_THRESHOLD = 70

# Alert settings
ALERT_RECIPIENTS = ["hr@amdox.com", "manager@amdox.com"]

# Privacy settings
ENABLE_ANONYMIZATION = True
DATA_RETENTION_DAYS = 90

# Model settings
TEXT_EMOTION_MODEL = "j-hartmann/emotion-english-distilroberta-base"
FACE_EMOTION_MODEL = "fer"  # FER (Facial Emotion Recognition)

# Streamlit settings
PAGE_TITLE = "Amdox AI-Powered Task Optimizer"
PAGE_ICON = "🎯"
LAYOUT = "wide"

# Team analytics settings
TEAM_MOOD_UPDATE_INTERVAL = 300  # seconds (5 minutes)

# Task recommendation settings
TASK_CATEGORIES = [
    "Creative Tasks",
    "Analytical Tasks",
    "Routine Tasks",
    "Collaborative Tasks",
    "Independent Tasks",
    "Physical Tasks",
    "Learning Tasks",
    "Break/Wellness"
]

# Mood-based task mapping
MOOD_TASK_MAPPING = {
    "happy": ["Creative Tasks", "Collaborative Tasks", "Learning Tasks"],
    "excited": ["Creative Tasks", "Collaborative Tasks", "Physical Tasks"],
    "neutral": ["Routine Tasks", "Analytical Tasks", "Independent Tasks"],
    "sad": ["Routine Tasks", "Independent Tasks", "Break/Wellness"],
    "stressed": ["Routine Tasks", "Break/Wellness", "Physical Tasks"],
    "anxious": ["Routine Tasks", "Break/Wellness", "Independent Tasks"],
    "angry": ["Physical Tasks", "Independent Tasks", "Break/Wellness"],
    "fear": ["Routine Tasks", "Break/Wellness", "Independent Tasks"],
    "surprise": ["Creative Tasks", "Learning Tasks", "Collaborative Tasks"],
    "disgust": ["Routine Tasks", "Independent Tasks", "Break/Wellness"]
}

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
ASSETS_DIR.mkdir(exist_ok=True)
