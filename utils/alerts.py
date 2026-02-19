"""
Alert system for stress management notifications
"""

import json
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import config


class AlertManager:
    """Manages stress alerts and notifications"""
    
    def __init__(self):
        self.stress_threshold = config.STRESS_THRESHOLD
    
    def check_stress_level(self, emotion, emotion_history):
        """
        Calculate stress level based on emotion and history
        Returns stress level (0-100) and whether alert should be triggered
        """
        # Define stress weights for emotions
        stress_weights = {
            "stressed": 100,
            "anxious": 90,
            "angry": 80,
            "fear": 75,
            "sad": 60,
            "disgust": 50,
            "surprise": 30,
            "neutral": 20,
            "happy": 10,
            "excited": 15
        }
        
        # Current emotion stress
        current_stress = stress_weights.get(emotion.lower(), 50)
        
        # Calculate historical stress (last 7 entries)
        if emotion_history and len(emotion_history) > 0:
            recent_emotions = emotion_history[:7]
            historical_stress = sum(
                stress_weights.get(e[1].lower(), 50) for e in recent_emotions
            ) / len(recent_emotions)
            
            # Weighted average: 70% current, 30% historical
            stress_level = (current_stress * 0.7) + (historical_stress * 0.3)
        else:
            stress_level = current_stress
        
        # Check if alert should be triggered
        trigger_alert = stress_level >= self.stress_threshold
        
        return stress_level, trigger_alert
    
    def generate_alert_message(self, user_name, stress_level, emotion):
        """Generate alert message for HR/Management"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        message = f"""
        STRESS ALERT - Amdox Task Optimizer
        
        Time: {timestamp}
        Employee: {user_name}
        Current Emotion: {emotion.title()}
        Stress Level: {stress_level:.1f}%
        
        Recommended Actions:
        - Schedule a check-in conversation
        - Offer counseling or stress management resources
        - Consider workload adjustments
        - Provide wellness break opportunities
        
        This is an automated alert. Please handle with care and confidentiality.
        """
        
        return message
    
    def send_alert(self, user_name, stress_level, emotion, recipients=None):
        """
        Send alert to HR/Management
        In production, this would send actual emails
        For demo, we'll just log the alert
        """
        recipients = recipients or config.ALERT_RECIPIENTS
        
        alert_message = self.generate_alert_message(user_name, stress_level, emotion)
        
        # In production environment, implement actual email sending
        # For demo purposes, we'll return the alert details
        alert_details = {
            "timestamp": datetime.now().isoformat(),
            "user_name": user_name,
            "stress_level": stress_level,
            "emotion": emotion,
            "recipients": recipients,
            "message": alert_message,
            "status": "logged"  # Would be "sent" in production
        }
        
        # Log alert to file
        self._log_alert(alert_details)
        
        return alert_details
    
    def _log_alert(self, alert_details):
        """Log alert to file"""
        log_file = config.DATA_DIR / "alert_log.json"
        
        # Read existing logs
        if log_file.exists():
            with open(log_file, 'r') as f:
                logs = json.load(f)
        else:
            logs = []
        
        # Append new alert
        logs.append(alert_details)
        
        # Save logs
        with open(log_file, 'w') as f:
            json.dump(logs, f, indent=2)
    
    def get_support_recommendations(self, stress_level, emotion):
        """
        Get personalized support recommendations based on stress level
        """
        recommendations = []
        
        if stress_level >= 90:
            recommendations.extend([
                "🚨 Immediate break recommended (15-30 minutes)",
                "📞 Consider reaching out to employee assistance program",
                "🧘 Try deep breathing exercises or meditation",
                "💬 Schedule urgent meeting with manager or HR"
            ])
        elif stress_level >= 70:
            recommendations.extend([
                "⏸️ Take a short break (10-15 minutes)",
                "🚶 Go for a brief walk",
                "💧 Stay hydrated and have a healthy snack",
                "📝 Write down your concerns to process them",
                "👥 Talk to a trusted colleague or friend"
            ])
        elif stress_level >= 50:
            recommendations.extend([
                "🌟 Practice mindfulness for 5 minutes",
                "📋 Prioritize tasks and focus on one thing at a time",
                "🎵 Listen to calming music",
                "💪 Do some light stretching exercises"
            ])
        else:
            recommendations.extend([
                "✅ You're doing well! Keep up the good work",
                "🎯 Maintain your current workflow",
                "🌱 Consider activities that maintain positive mood"
            ])
        
        # Emotion-specific recommendations
        emotion_specific = {
            "anxious": ["📚 Break large tasks into smaller steps", "🧠 Focus on what you can control"],
            "angry": ["🥊 Try physical activity to release tension", "🗣️ Express concerns constructively"],
            "sad": ["☀️ Get some natural light if possible", "🤝 Reach out for social support"],
            "stressed": ["⏰ Review and adjust deadlines if needed", "🎯 Delegate tasks where possible"]
        }
        
        if emotion.lower() in emotion_specific:
            recommendations.extend(emotion_specific[emotion.lower()])
        
        return recommendations
    
    def create_wellness_plan(self, user_history):
        """
        Create personalized wellness plan based on user history
        """
        if not user_history or len(user_history) == 0:
            return None
        
        # Analyze patterns
        emotions = [e[1] for e in user_history]
        emotion_counts = {}
        for emotion in emotions:
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
        
        # Find most common emotion
        most_common = max(emotion_counts, key=emotion_counts.get)
        
        wellness_plan = {
            "analysis": f"Most common emotion: {most_common}",
            "pattern_detected": len(user_history),
            "recommendations": self.get_support_recommendations(70, most_common),
            "suggested_activities": [
                "Morning meditation (10 minutes)",
                "Afternoon walk (15 minutes)",
                "End-of-day reflection (5 minutes)"
            ],
            "resources": [
                "Employee Assistance Program (EAP)",
                "Mental Health First Aid resources",
                "Stress management workshops",
                "Mindfulness app subscriptions"
            ]
        }
        
        return wellness_plan
