"""
Task recommendation engine based on detected emotions
"""

import json
import random
import config


class TaskRecommender:
    """Recommends tasks based on user's emotional state"""
    
    def __init__(self):
        self.mood_task_mapping = config.MOOD_TASK_MAPPING
        self.task_database = self._load_task_database()
    
    def _load_task_database(self):
        """Load or create task database"""
        if config.TASKS_DATASET_PATH.exists():
            with open(config.TASKS_DATASET_PATH, 'r') as f:
                return json.load(f)
        else:
            # Create default task database
            task_db = self._create_default_task_database()
            with open(config.TASKS_DATASET_PATH, 'w') as f:
                json.dump(task_db, f, indent=2)
            return task_db
    
    def _create_default_task_database(self):
        """Create comprehensive task database"""
        return {
            "Creative Tasks": [
                {
                    "name": "Brainstorm new feature ideas",
                    "description": "Generate innovative ideas for product improvements",
                    "duration": "30-60 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Design mockups or prototypes",
                    "description": "Create visual designs for upcoming projects",
                    "duration": "60-90 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Write creative content",
                    "description": "Blog posts, marketing copy, or documentation",
                    "duration": "45-90 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Ideate solutions to challenges",
                    "description": "Creative problem-solving session",
                    "duration": "30-45 minutes",
                    "energy_level": "high"
                }
            ],
            "Analytical Tasks": [
                {
                    "name": "Data analysis and reporting",
                    "description": "Analyze metrics and create reports",
                    "duration": "60-120 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Code review",
                    "description": "Review team member's code for quality",
                    "duration": "30-60 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Bug investigation",
                    "description": "Debug and troubleshoot technical issues",
                    "duration": "45-90 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Performance optimization",
                    "description": "Optimize system performance and efficiency",
                    "duration": "60-120 minutes",
                    "energy_level": "high"
                }
            ],
            "Routine Tasks": [
                {
                    "name": "Email management",
                    "description": "Respond to emails and organize inbox",
                    "duration": "20-30 minutes",
                    "energy_level": "low"
                },
                {
                    "name": "Update documentation",
                    "description": "Maintain and update project documentation",
                    "duration": "30-45 minutes",
                    "energy_level": "low"
                },
                {
                    "name": "File organization",
                    "description": "Organize files and digital workspace",
                    "duration": "20-30 minutes",
                    "energy_level": "low"
                },
                {
                    "name": "Time tracking and logging",
                    "description": "Update timesheets and project logs",
                    "duration": "15-20 minutes",
                    "energy_level": "low"
                }
            ],
            "Collaborative Tasks": [
                {
                    "name": "Team meeting",
                    "description": "Participate in team discussions and planning",
                    "duration": "30-60 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Pair programming",
                    "description": "Collaborate on code with a teammate",
                    "duration": "60-90 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Knowledge sharing session",
                    "description": "Share expertise with team members",
                    "duration": "30-45 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Client presentation",
                    "description": "Present work or updates to stakeholders",
                    "duration": "30-60 minutes",
                    "energy_level": "high"
                }
            ],
            "Independent Tasks": [
                {
                    "name": "Deep work session",
                    "description": "Focus on complex individual tasks",
                    "duration": "90-120 minutes",
                    "energy_level": "high"
                },
                {
                    "name": "Research and learning",
                    "description": "Learn new technologies or methodologies",
                    "duration": "60-90 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Writing technical specs",
                    "description": "Create detailed technical documentation",
                    "duration": "60-90 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Personal project work",
                    "description": "Work on individual initiatives",
                    "duration": "45-90 minutes",
                    "energy_level": "medium"
                }
            ],
            "Physical Tasks": [
                {
                    "name": "Walking meeting",
                    "description": "Conduct meeting while walking",
                    "duration": "15-30 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Workspace organization",
                    "description": "Organize physical workspace",
                    "duration": "20-30 minutes",
                    "energy_level": "low"
                },
                {
                    "name": "Equipment setup",
                    "description": "Set up or configure physical equipment",
                    "duration": "30-45 minutes",
                    "energy_level": "medium"
                }
            ],
            "Learning Tasks": [
                {
                    "name": "Online course module",
                    "description": "Complete training or course material",
                    "duration": "30-60 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Tutorial or workshop",
                    "description": "Follow guided learning materials",
                    "duration": "45-90 minutes",
                    "energy_level": "medium"
                },
                {
                    "name": "Read technical articles",
                    "description": "Stay updated with industry trends",
                    "duration": "20-30 minutes",
                    "energy_level": "low"
                }
            ],
            "Break/Wellness": [
                {
                    "name": "Short break",
                    "description": "5-10 minute rest and recharge",
                    "duration": "5-10 minutes",
                    "energy_level": "restorative"
                },
                {
                    "name": "Meditation or mindfulness",
                    "description": "Practice stress reduction techniques",
                    "duration": "10-20 minutes",
                    "energy_level": "restorative"
                },
                {
                    "name": "Walk outside",
                    "description": "Get fresh air and movement",
                    "duration": "15-20 minutes",
                    "energy_level": "restorative"
                },
                {
                    "name": "Social chat",
                    "description": "Casual conversation with colleagues",
                    "duration": "10-15 minutes",
                    "energy_level": "restorative"
                },
                {
                    "name": "Stretching exercises",
                    "description": "Physical wellness break",
                    "duration": "10-15 minutes",
                    "energy_level": "restorative"
                }
            ]
        }
    
    def recommend_tasks(self, emotion, num_recommendations=5):
        """
        Recommend tasks based on detected emotion
        Returns list of recommended tasks with categories
        """
        emotion = emotion.lower()
        
        # Get suitable task categories for this emotion
        suitable_categories = self.mood_task_mapping.get(emotion, ["Routine Tasks"])
        
        recommendations = []
        
        # Get tasks from suitable categories
        for category in suitable_categories:
            if category in self.task_database:
                tasks = self.task_database[category]
                for task in tasks:
                    recommendations.append({
                        "task": task,
                        "category": category,
                        "suitability_score": self._calculate_suitability(emotion, category)
                    })
        
        # Sort by suitability score
        recommendations.sort(key=lambda x: x['suitability_score'], reverse=True)
        
        # Return top N recommendations
        return recommendations[:num_recommendations]
    
    def _calculate_suitability(self, emotion, category):
        """
        Calculate how suitable a task category is for an emotion
        """
        # Priority mapping (higher = more suitable)
        emotion_category_scores = {
            "happy": {
                "Creative Tasks": 0.95,
                "Collaborative Tasks": 0.90,
                "Learning Tasks": 0.85,
                "Analytical Tasks": 0.75
            },
            "excited": {
                "Creative Tasks": 1.0,
                "Collaborative Tasks": 0.95,
                "Physical Tasks": 0.85,
                "Learning Tasks": 0.80
            },
            "neutral": {
                "Routine Tasks": 0.90,
                "Analytical Tasks": 0.85,
                "Independent Tasks": 0.80
            },
            "sad": {
                "Routine Tasks": 0.90,
                "Independent Tasks": 0.80,
                "Break/Wellness": 0.85
            },
            "stressed": {
                "Routine Tasks": 0.85,
                "Break/Wellness": 1.0,
                "Physical Tasks": 0.75
            },
            "anxious": {
                "Routine Tasks": 0.90,
                "Break/Wellness": 0.95,
                "Independent Tasks": 0.75
            },
            "angry": {
                "Physical Tasks": 0.90,
                "Independent Tasks": 0.80,
                "Break/Wellness": 0.85
            }
        }
        
        # Get score or default to 0.5
        return emotion_category_scores.get(emotion, {}).get(category, 0.5)
    
    def get_task_by_category(self, category):
        """Get all tasks in a specific category"""
        return self.task_database.get(category, [])
    
    def add_custom_task(self, category, task_data):
        """Add a custom task to the database"""
        if category not in self.task_database:
            self.task_database[category] = []
        
        self.task_database[category].append(task_data)
        
        # Save to file
        with open(config.TASKS_DATASET_PATH, 'w') as f:
            json.dump(self.task_database, f, indent=2)
    
    def get_productivity_tips(self, emotion):
        """Get productivity tips based on emotion"""
        tips = {
            "happy": [
                "Great mindset for tackling creative challenges!",
                "Consider collaborative projects - your positive energy can inspire others",
                "This is a good time for brainstorming sessions"
            ],
            "excited": [
                "Channel your energy into creative or innovative tasks",
                "Perfect time for presentations or client meetings",
                "Consider starting new projects or initiatives"
            ],
            "neutral": [
                "Good state for focused, analytical work",
                "Ideal for routine tasks and documentation",
                "Maintain steady progress on ongoing projects"
            ],
            "sad": [
                "Consider low-pressure, routine tasks",
                "Take breaks when needed - your wellbeing matters",
                "Simple, achievable tasks can help build momentum"
            ],
            "stressed": [
                "Prioritize urgent tasks but don't overload",
                "Take regular short breaks",
                "Consider delegation where possible",
                "Break large tasks into smaller, manageable chunks"
            ],
            "anxious": [
                "Focus on familiar, routine tasks",
                "Create a clear task list to reduce uncertainty",
                "Avoid multitasking - focus on one thing at a time",
                "Practice grounding techniques when needed"
            ],
            "angry": [
                "Physical activity can help release tension",
                "Avoid high-stakes meetings if possible",
                "Focus on independent tasks",
                "Take a break to cool down before important decisions"
            ]
        }
        
        return tips.get(emotion.lower(), ["Take care of yourself and work at a comfortable pace"])
