"""
Database utilities for storing and retrieving emotion history
"""

import sqlite3
import json
from datetime import datetime, timedelta
from pathlib import Path
import config


class DatabaseManager:
    """Manages SQLite database operations"""
    
    def __init__(self, db_path=None):
        self.db_path = db_path or config.DATABASE_PATH
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Emotion history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS emotion_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                user_name TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                emotion TEXT NOT NULL,
                confidence REAL,
                input_type TEXT,
                anonymized BOOLEAN DEFAULT 0
            )
        """)
        
        # Task recommendations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS task_recommendations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                emotion TEXT NOT NULL,
                recommended_task TEXT,
                task_category TEXT,
                accepted BOOLEAN
            )
        """)
        
        # Stress alerts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS stress_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                user_name TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                stress_level REAL,
                alert_sent BOOLEAN DEFAULT 0,
                action_taken TEXT
            )
        """)
        
        conn.commit()
        conn.close()
    
    def save_emotion(self, user_id, emotion, confidence=None, 
                     input_type="text", user_name=None, anonymized=False):
        """Save emotion detection result"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO emotion_history 
            (user_id, user_name, emotion, confidence, input_type, anonymized)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, user_name, emotion, confidence, input_type, anonymized))
        
        conn.commit()
        conn.close()
    
    def get_user_emotions(self, user_id, days=30):
        """Get emotion history for a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        date_limit = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            SELECT timestamp, emotion, confidence, input_type
            FROM emotion_history
            WHERE user_id = ? AND timestamp >= ?
            ORDER BY timestamp DESC
        """, (user_id, date_limit))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def save_task_recommendation(self, user_id, emotion, task, category, accepted=None):
        """Save task recommendation"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO task_recommendations 
            (user_id, emotion, recommended_task, task_category, accepted)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, emotion, task, category, accepted))
        
        conn.commit()
        conn.close()
    
    def save_stress_alert(self, user_id, stress_level, user_name=None, 
                         alert_sent=False, action_taken=None):
        """Save stress alert"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO stress_alerts 
            (user_id, user_name, stress_level, alert_sent, action_taken)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, user_name, stress_level, alert_sent, action_taken))
        
        conn.commit()
        conn.close()
    
    def get_team_mood_analytics(self, days=7):
        """Get team-wide mood analytics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        date_limit = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            SELECT emotion, COUNT(*) as count, 
                   AVG(confidence) as avg_confidence,
                   DATE(timestamp) as date
            FROM emotion_history
            WHERE timestamp >= ?
            GROUP BY emotion, DATE(timestamp)
            ORDER BY date DESC
        """, (date_limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def get_stress_statistics(self, days=30):
        """Get stress alert statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        date_limit = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            SELECT user_id, COUNT(*) as alert_count, 
                   AVG(stress_level) as avg_stress
            FROM stress_alerts
            WHERE timestamp >= ?
            GROUP BY user_id
            ORDER BY alert_count DESC
        """, (date_limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def cleanup_old_data(self, retention_days=None):
        """Delete data older than retention period"""
        retention_days = retention_days or config.DATA_RETENTION_DAYS
        
        conn = self.get_connection()
        cursor = conn.cursor()
        
        date_limit = datetime.now() - timedelta(days=retention_days)
        
        # Clean emotion history
        cursor.execute("""
            DELETE FROM emotion_history
            WHERE timestamp < ?
        """, (date_limit,))
        
        # Clean task recommendations
        cursor.execute("""
            DELETE FROM task_recommendations
            WHERE timestamp < ?
        """, (date_limit,))
        
        # Clean stress alerts
        cursor.execute("""
            DELETE FROM stress_alerts
            WHERE timestamp < ?
        """, (date_limit,))
        
        conn.commit()
        conn.close()
