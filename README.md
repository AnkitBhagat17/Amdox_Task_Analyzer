# Amdox AI-Powered Task Optimizer

🎯 An intelligent workplace wellness system that analyzes employee emotions and recommends optimal tasks to enhance productivity and well-being.

## 🌟 Features

### 1. **Real-Time Emotion Detection**
- **Text Analysis**: NLP-based emotion detection from written input
- **Facial Expression**: Computer vision analysis of facial emotions
- **Voice Analysis**: Speech-based emotion recognition (Coming Soon)

### 2. **Smart Task Recommendations**
- Mood-based task suggestions
- Personalized productivity tips
- Task suitability scoring
- Multiple task categories

### 3. **Historical Mood Tracking**
- Long-term emotion trend analysis
- Visual mood timelines
- Pattern recognition
- Statistical insights

### 4. **Stress Management Alerts**
- Automated stress level detection
- HR notification system
- Wellness recommendations
- Support resource links

### 5. **Team Mood Analytics**
- Aggregated team insights
- Anonymized data visualization
- Team morale tracking
- Productivity correlation

### 6. **Data Privacy & Security**
- End-to-end encryption
- User anonymization
- PII removal
- GDPR compliance

## 🏗️ Architecture

```
Frontend: Streamlit Web Application
├── User Interface & Interactions
├── Real-time Visualization
└── Multi-tab Navigation

Backend: Python Processing Layer
├── ML Models (Transformers, Computer Vision)
├── Database Management (SQLite)
├── Privacy Management
└── Alert System

Data Layer: SQLite Database
├── Emotion History
├── Task Recommendations
└── Stress Alerts
```

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)
- 4GB+ RAM
- Webcam (optional, for facial detection)
- Microphone (optional, for voice detection)

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
# Create project directory
mkdir amdox-task-optimizer
cd amdox-task-optimizer
```

### Step 2: Set Up Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# If you encounter issues, install packages individually:
pip install streamlit pandas numpy scikit-learn
pip install transformers torch
pip install opencv-python fer
pip install plotly sqlalchemy cryptography
```

### Step 4: Download Pre-trained Models

The application will automatically download required models on first run:
- Emotion detection model: `j-hartmann/emotion-english-distilroberta-base`
- Face detection model: FER (Facial Emotion Recognition)

## 🎮 Running the Application

### Local Development

```bash
# Navigate to project directory
cd amdox-task-optimizer

# Run Streamlit app
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Custom Port

```bash
streamlit run app.py --server.port 8080
```

### Remote Access

```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

## 📁 Project Structure

```
amdox-task-optimizer/
│
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── models/                         # ML Models
│   ├── __init__.py
│   ├── emotion_detector.py         # Text emotion detection
│   ├── face_emotion_detector.py    # Facial emotion detection
│   └── task_recommender.py         # Task recommendation engine
│
├── utils/                          # Utilities
│   ├── __init__.py
│   ├── database.py                 # Database operations
│   ├── privacy.py                  # Privacy & encryption
│   └── alerts.py                   # Alert system
│
└── data/                           # Data storage
    ├── emotion_history.db          # SQLite database (auto-created)
    └── tasks_dataset.json          # Task recommendations (auto-created)
```

## 🎯 Usage Guide

### For Individual Users

1. **Enter Your Name**
   - Open the application
   - Enter your name in the sidebar
   - This creates your anonymous user profile

2. **Detect Your Emotion**
   - Go to "Emotion Detection" tab
   - Choose detection method (Text or Facial)
   - Share your feelings or upload an image
   - View detected emotion and confidence score

3. **Get Task Recommendations**
   - Navigate to "Task Recommendations" tab
   - Review personalized task suggestions
   - Accept tasks that fit your current mood
   - Follow productivity tips

4. **Track Your Mood**
   - Visit "Mood History" tab
   - Analyze your emotion patterns
   - View trends and statistics
   - Identify stress triggers

5. **Manage Stress**
   - Check "Stress Management" tab
   - Monitor your stress level
   - Access wellness resources
   - Review support recommendations

### For Managers/HR

1. **Team Analytics**
   - Access "Team Analytics" tab
   - View aggregated team mood data
   - Monitor team morale trends
   - Identify team-wide issues

2. **Stress Alerts**
   - Receive automated alerts for high-stress individuals
   - Review alert history
   - Provide timely support

## 🔧 Configuration

Edit `config.py` to customize:

```python
# Stress threshold (0-100)
STRESS_THRESHOLD = 70

# Data retention period
DATA_RETENTION_DAYS = 90

# Enable/disable anonymization
ENABLE_ANONYMIZATION = True

# Alert recipients
ALERT_RECIPIENTS = ["hr@company.com", "manager@company.com"]
```

## 🚢 Deployment Options

### Option 1: Streamlit Cloud (Easiest)

1. Push code to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Connect your GitHub repository
4. Deploy with one click

### Option 2: Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py --server.port $PORT" > Procfile

# Deploy to Heroku
heroku create amdox-task-optimizer
git push heroku main
```

### Option 3: AWS EC2

```bash
# On EC2 instance
sudo apt-get update
sudo apt-get install python3-pip
pip3 install -r requirements.txt

# Run with nohup
nohup streamlit run app.py --server.port 8501 &
```

### Option 4: Docker

```dockerfile
# Create Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

```bash
# Build and run
docker build -t amdox-task-optimizer .
docker run -p 8501:8501 amdox-task-optimizer
```

## 🧪 Testing

### Unit Tests

```bash
# Run tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_models.py
```

### Manual Testing Checklist

- [ ] Text emotion detection works
- [ ] Facial emotion detection works
- [ ] Task recommendations appear
- [ ] Database saves data correctly
- [ ] Stress alerts trigger appropriately
- [ ] Privacy features function
- [ ] Visualizations render properly

## 🔐 Security Best Practices

1. **Database Security**
   - SQLite database has restricted permissions
   - Regular backups recommended
   - Implement database encryption for production

2. **API Keys**
   - Store sensitive keys in environment variables
   - Use `.env` file (don't commit to git)
   - Rotate keys regularly

3. **Data Privacy**
   - Enable anonymization in production
   - Implement data retention policies
   - Comply with local privacy laws

4. **Access Control**
   - Implement user authentication for production
   - Role-based access control (RBAC)
   - Audit logs for sensitive operations

## 📊 Performance Optimization

1. **Model Loading**
   - Models are cached using `@st.cache_resource`
   - First load may take 30-60 seconds
   - Subsequent loads are instant

2. **Database Queries**
   - Indexed queries for fast retrieval
   - Batch operations where possible
   - Regular database optimization

3. **Image Processing**
   - Resize large images before processing
   - Use appropriate compression
   - Cache processed results

## 🐛 Troubleshooting

### Issue: Models not loading

```bash
# Clear cache and reinstall
pip cache purge
pip install transformers --upgrade
pip install torch --upgrade
```

### Issue: Database errors

```bash
# Delete and recreate database
rm data/emotion_history.db
# Restart application
```

### Issue: Port already in use

```bash
# Use different port
streamlit run app.py --server.port 8502
```

### Issue: Memory errors

```python
# In config.py, reduce model size
TEXT_EMOTION_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
```

## 📈 Future Enhancements

- [ ] Voice/Speech emotion detection
- [ ] Integration with calendar apps
- [ ] Mobile application
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Email notification system
- [ ] Slack/Teams integration
- [ ] Export reports (PDF/Excel)
- [ ] User authentication system
- [ ] Admin dashboard

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is for internship demonstration purposes.

## 👥 Support

For issues or questions:
- Create an issue in the repository
- Contact: support@amdox.com

## 🙏 Acknowledgments

- Hugging Face for transformer models
- FER library for facial emotion recognition
- Streamlit for the amazing web framework
- OpenCV for computer vision capabilities

## 📚 References

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Transformers Documentation](https://huggingface.co/docs/transformers/)
- [FER Documentation](https://github.com/justinshenk/fer)
- [Emotion Detection Research Papers]

---

**Built with ❤️ for enhancing workplace wellness**
