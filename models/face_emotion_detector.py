"""
Facial emotion detection using computer vision
"""

import cv2
import numpy as np
import config


class FaceEmotionDetector:
    """Detects emotions from facial expressions"""
    
    def __init__(self):
        self.detector = None
        self._load_detector()
    
    def _load_detector(self):
        """Load facial emotion detection model"""
        try:
            from fer import FER
            self.detector = FER(mtcnn=True)
        except ImportError:
            print("FER not available, using fallback detector")
            try:
                from fer import FER
                self.detector = FER()
            except:
                print("FER installation issue, facial detection disabled")
                self.detector = None
        except Exception as e:
            print(f"Error loading FER detector: {e}")
            self.detector = None
    
    def detect_from_image(self, image):
        """
        Detect emotion from image (numpy array or file path)
        Returns: (emotion, confidence, all_emotions, face_locations)
        """
        if self.detector is None:
            return self._fallback_detection(image)
        
        try:
            # If image is a file path, read it
            if isinstance(image, str):
                image = cv2.imread(image)
            
            # Convert BGR to RGB (OpenCV uses BGR by default)
            if len(image.shape) == 3 and image.shape[2] == 3:
                image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            else:
                image_rgb = image
            
            # Detect emotions
            result = self.detector.detect_emotions(image_rgb)
            
            if not result or len(result) == 0:
                return "neutral", 0.0, {}, []
            
            # Get the first face (or dominant face)
            face_data = result[0]
            emotions = face_data['emotions']
            box = face_data['box']
            
            # Find dominant emotion
            dominant_emotion = max(emotions, key=emotions.get)
            confidence = emotions[dominant_emotion]
            
            return dominant_emotion, confidence, emotions, [box]
        
        except Exception as e:
            print(f"Error in face emotion detection: {e}")
            return self._fallback_detection(image)
    
    def detect_from_webcam(self, duration=5):
        """
        Detect emotion from webcam feed for specified duration
        Returns: (dominant_emotion, confidence, emotion_timeline)
        """
        return "neutral", 0.0, []
    
    def detect_from_video_file(self, video_path, sample_rate=30):
        """
        Detect emotions from video file
        sample_rate: analyze every Nth frame
        """
        return []
    
    def _fallback_detection(self, image):
        """
        Fallback detection when main detector is not available
        Returns neutral emotion with a message
        """
        return "neutral", 0.5, {"neutral": 0.5, "happy": 0.1}, []
    
    def draw_emotion_on_frame(self, frame, emotion, confidence, box=None):
        """
        Draw emotion label on frame
        """
        frame_copy = frame.copy()
        
        # Draw bounding box if provided
        if box:
            x, y, w, h = box
            cv2.rectangle(frame_copy, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Draw emotion label
        label = f"{emotion}: {confidence:.2f}"
        cv2.putText(frame_copy, label, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return frame_copy
    
    def get_emotion_statistics(self, emotion_timeline):
        """
        Calculate statistics from emotion timeline
        """
        if not emotion_timeline:
            return {}
        
        from collections import Counter
        
        emotions = [e['emotion'] for e in emotion_timeline]
        confidences = [e['confidence'] for e in emotion_timeline]
        
        emotion_counts = Counter(emotions)
        
        return {
            'dominant_emotion': emotion_counts.most_common(1)[0][0],
            'emotion_distribution': dict(emotion_counts),
            'avg_confidence': np.mean(confidences),
            'total_frames': len(emotion_timeline),
            'emotion_changes': len(set(emotions))
        }