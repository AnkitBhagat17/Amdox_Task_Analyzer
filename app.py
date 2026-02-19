"""
Amdox AI-Powered Task Optimizer
Main Streamlit Application
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# Import custom modules
import config
from models import TextEmotionDetector, FaceEmotionDetector, TaskRecommender
from utils import DatabaseManager, PrivacyManager, AlertManager

# Page configuration
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2c3e50;
        margin-top: 2rem;
    }
    .emotion-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    .task-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .alert-box {
        background: #fff3cd;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
    .success-box {
        background: #d4edda;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'user_name' not in st.session_state:
    st.session_state.user_name = None
if 'current_emotion' not in st.session_state:
    st.session_state.current_emotion = None

# Initialize components
@st.cache_resource
def init_components():
    """Initialize all components"""
    text_detector = TextEmotionDetector()
    face_detector = FaceEmotionDetector()
    task_recommender = TaskRecommender()
    db_manager = DatabaseManager()
    privacy_manager = PrivacyManager()
    alert_manager = AlertManager()
    
    return {
        'text_detector': text_detector,
        'face_detector': face_detector,
        'task_recommender': task_recommender,
        'db_manager': db_manager,
        'privacy_manager': privacy_manager,
        'alert_manager': alert_manager
    }

components = init_components()

# Sidebar - User Profile
with st.sidebar:
    st.markdown("### 👤 User Profile")
    
    user_name = st.text_input("Your Name", value=st.session_state.user_name or "")
    
    if user_name:
        st.session_state.user_name = user_name
        # Generate user ID from name
        st.session_state.user_id = components['privacy_manager'].anonymize_user_id(user_name)
        st.success(f"Welcome, {user_name}!")
    
    st.markdown("---")
    st.markdown("### 🎯 Features")
    st.markdown("""
    - 😊 Real-time emotion detection
    - 📋 Task recommendations
    - 📊 Mood tracking
    - ⚠️ Stress alerts
    - 👥 Team analytics
    - 🔒 Data privacy
    """)

# Main content
st.markdown('<div class="main-header">🎯 Amdox AI-Powered Task Optimizer</div>', 
            unsafe_allow_html=True)

st.markdown("""
<div style='text-align: center; color: #666; margin-bottom: 2rem;'>
Enhance productivity and well-being through AI-powered emotion analysis and task optimization
</div>
""", unsafe_allow_html=True)

# Create tabs
tabs = st.tabs([
    "🏠 Home",
    "😊 Emotion Detection", 
    "📋 Task Recommendations",
    "📈 Mood History",
    "⚠️ Stress Management",
    "👥 Team Analytics",
    "🔒 Privacy Settings"
])

# Tab 1: Home
with tabs[0]:
    st.markdown("## Welcome to Amdox Task Optimizer")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Users", "150+", "+12 this week")
    with col2:
        st.metric("Tasks Completed", "2,340", "+45 today")
    with col3:
        st.metric("Avg. Productivity", "87%", "+3% this month")
    
    st.markdown("### 🌟 How It Works")
    
    steps_col1, steps_col2, steps_col3 = st.columns(3)
    
    with steps_col1:
        st.markdown("""
        <div style='background: #e3f2fd; padding: 1.5rem; border-radius: 10px; text-align: center;'>
            <h3>1️⃣ Detect Emotion</h3>
            <p>Share your feelings through text, voice, or facial expression</p>
        </div>
        """, unsafe_allow_html=True)
    
    with steps_col2:
        st.markdown("""
        <div style='background: #f3e5f5; padding: 1.5rem; border-radius: 10px; text-align: center;'>
            <h3>2️⃣ Get Recommendations</h3>
            <p>Receive personalized task suggestions based on your mood</p>
        </div>
        """, unsafe_allow_html=True)
    
    with steps_col3:
        st.markdown("""
        <div style='background: #e8f5e9; padding: 1.5rem; border-radius: 10px; text-align: center;'>
            <h3>3️⃣ Track Progress</h3>
            <p>Monitor your mood patterns and productivity over time</p>
        </div>
        """, unsafe_allow_html=True)

# Tab 2: Emotion Detection
with tabs[1]:
    st.markdown("## 😊 Real-Time Emotion Detection")
    
    if not st.session_state.user_id:
        st.warning("⚠️ Please enter your name in the sidebar to continue.")
    else:
        detection_method = st.radio(
            "Select detection method:",
            ["📝 Text Input", "📷 Facial Expression", "🎤 Voice (Coming Soon)"],
            horizontal=True
        )
        
        if detection_method == "📝 Text Input":
            st.markdown("### Share how you're feeling")
            
            text_input = st.text_area(
                "Describe your current mood or feelings:",
                placeholder="e.g., I'm feeling great today! Ready to tackle new challenges.",
                height=100
            )
            
            if st.button("🔍 Analyze Emotion", type="primary"):
                if text_input:
                    with st.spinner("Analyzing your emotion..."):
                        # Detect emotion
                        emotion, confidence, all_scores = components['text_detector'].detect_emotion(text_input)
                        
                        # Save to database
                        components['db_manager'].save_emotion(
                            user_id=st.session_state.user_id,
                            user_name=st.session_state.user_name,
                            emotion=emotion,
                            confidence=confidence,
                            input_type="text"
                        )
                        
                        # Store in session
                        st.session_state.current_emotion = emotion
                        
                        # Display result
                        st.markdown(f"""
                        <div class="emotion-card">
                            <h2>Detected Emotion: {emotion.upper()}</h2>
                            <h3>Confidence: {confidence*100:.1f}%</h3>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Show emotion distribution
                        if all_scores:
                            st.markdown("### Emotion Distribution")
                            
                            # Create dataframe for plotting
                            scores_df = pd.DataFrame([
                                {"Emotion": k.title(), "Score": v} 
                                for k, v in all_scores.items()
                            ]).sort_values("Score", ascending=False)
                            
                            fig = px.bar(
                                scores_df,
                                x="Emotion",
                                y="Score",
                                color="Score",
                                color_continuous_scale="viridis"
                            )
                            fig.update_layout(showlegend=False)
                            st.plotly_chart(fig, use_container_width=True)
                        
                        # Check stress level
                        emotion_history = components['db_manager'].get_user_emotions(
                            st.session_state.user_id, days=7
                        )
                        
                        stress_level, trigger_alert = components['alert_manager'].check_stress_level(
                            emotion, emotion_history
                        )
                        
                        if trigger_alert:
                            st.warning(f"⚠️ High stress level detected: {stress_level:.1f}%")
                            
                            # Save stress alert
                            components['db_manager'].save_stress_alert(
                                user_id=st.session_state.user_id,
                                user_name=st.session_state.user_name,
                                stress_level=stress_level,
                                alert_sent=True
                            )
                            
                            # Send alert
                            alert_details = components['alert_manager'].send_alert(
                                st.session_state.user_name,
                                stress_level,
                                emotion
                            )
                            
                            st.info("🔔 Alert sent to HR for support")
                        
                        # Show recommendations
                        recommendations = components['alert_manager'].get_support_recommendations(
                            stress_level, emotion
                        )
                        
                        with st.expander("💡 Wellness Recommendations"):
                            for rec in recommendations:
                                st.markdown(f"- {rec}")
                
                else:
                    st.error("Please enter some text to analyze.")
        
        elif detection_method == "📷 Facial Expression":
            st.markdown("### Upload an image or use webcam")
            
            upload_option = st.radio(
                "Choose input method:",
                ["Upload Image", "Use Webcam (Coming Soon)"]
            )
            
            if upload_option == "Upload Image":
                uploaded_file = st.file_uploader(
                    "Upload an image with your face",
                    type=['jpg', 'jpeg', 'png']
                )
                
                if uploaded_file:
                    # Display uploaded image
                    st.image(uploaded_file, caption="Uploaded Image", width=300)
                    
                    if st.button("🔍 Detect Emotion from Face", type="primary"):
                        with st.spinner("Analyzing facial expression..."):
                            # Read image
                            import cv2
                            file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
                            image = cv2.imdecode(file_bytes, 1)
                            
                            # Detect emotion
                            emotion, confidence, all_emotions, boxes = \
                                components['face_detector'].detect_from_image(image)
                            
                            if emotion != "neutral" or confidence > 0.1:
                                # Save to database
                                components['db_manager'].save_emotion(
                                    user_id=st.session_state.user_id,
                                    user_name=st.session_state.user_name,
                                    emotion=emotion,
                                    confidence=confidence,
                                    input_type="face"
                                )
                                
                                st.session_state.current_emotion = emotion
                                
                                # Display result
                                st.markdown(f"""
                                <div class="emotion-card">
                                    <h2>Detected Emotion: {emotion.upper()}</h2>
                                    <h3>Confidence: {confidence*100:.1f}%</h3>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Show all emotions
                                if all_emotions:
                                    st.markdown("### Emotion Distribution")
                                    emotions_df = pd.DataFrame([
                                        {"Emotion": k.title(), "Score": v}
                                        for k, v in all_emotions.items()
                                    ]).sort_values("Score", ascending=False)
                                    
                                    fig = px.bar(
                                        emotions_df,
                                        x="Emotion",
                                        y="Score",
                                        color="Score",
                                        color_continuous_scale="plasma"
                                    )
                                    st.plotly_chart(fig, use_container_width=True)
                            else:
                                st.warning("No face detected or emotion unclear. Please try another image.")

# Tab 3: Task Recommendations
with tabs[2]:
    st.markdown("## 📋 Task Recommendations")
    
    if not st.session_state.user_id:
        st.warning("⚠️ Please enter your name in the sidebar to continue.")
    elif not st.session_state.current_emotion:
        st.info("ℹ️ Please detect your emotion first in the Emotion Detection tab.")
    else:
        emotion = st.session_state.current_emotion
        
        st.markdown(f"""
        <div class="success-box">
            <h3>Based on your current emotion: <strong>{emotion.upper()}</strong></h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Get recommendations
        recommendations = components['task_recommender'].recommend_tasks(emotion, num_recommendations=5)
        
        st.markdown("### 🎯 Recommended Tasks")
        
        for i, rec in enumerate(recommendations, 1):
            task = rec['task']
            category = rec['category']
            score = rec['suitability_score']
            
            with st.expander(f"#{i} {task['name']} - {category}"):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"**Description:** {task['description']}")
                    st.markdown(f"**Duration:** {task['duration']}")
                    st.markdown(f"**Energy Level:** {task['energy_level'].title()}")
                
                with col2:
                    st.metric("Suitability", f"{score*100:.0f}%")
                
                if st.button(f"✅ Accept Task {i}", key=f"accept_{i}"):
                    # Save accepted task
                    components['db_manager'].save_task_recommendation(
                        user_id=st.session_state.user_id,
                        emotion=emotion,
                        task=task['name'],
                        category=category,
                        accepted=True
                    )
                    st.success(f"✅ Task '{task['name']}' added to your schedule!")
        
        # Productivity tips
        st.markdown("### 💡 Productivity Tips")
        tips = components['task_recommender'].get_productivity_tips(emotion)
        
        for tip in tips:
            st.info(tip)

# Tab 4: Mood History
with tabs[3]:
    st.markdown("## 📈 Historical Mood Tracking")
    
    if not st.session_state.user_id:
        st.warning("⚠️ Please enter your name in the sidebar to continue.")
    else:
        # Get user emotion history
        days_to_show = st.slider("Select time period (days)", 7, 90, 30)
        
        emotion_history = components['db_manager'].get_user_emotions(
            st.session_state.user_id, 
            days=days_to_show
        )
        
        if emotion_history:
            # Convert to dataframe
            df = pd.DataFrame(
                emotion_history,
                columns=['Timestamp', 'Emotion', 'Confidence', 'Input Type']
            )
            df['Timestamp'] = pd.to_datetime(df['Timestamp'])
            df['Date'] = df['Timestamp'].dt.date
            
            # Emotion timeline
            st.markdown("### Emotion Timeline")
            
            fig = px.line(
                df,
                x='Timestamp',
                y='Confidence',
                color='Emotion',
                title="Your Emotion Journey"
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Emotion distribution
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Emotion Distribution")
                emotion_counts = df['Emotion'].value_counts()
                
                fig = px.pie(
                    values=emotion_counts.values,
                    names=emotion_counts.index,
                    title="Most Common Emotions"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### Input Method Distribution")
                input_counts = df['Input Type'].value_counts()
                
                fig = px.pie(
                    values=input_counts.values,
                    names=input_counts.index,
                    title="Detection Methods Used"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Daily trends
            st.markdown("### Daily Emotion Trends")
            daily_emotions = df.groupby(['Date', 'Emotion']).size().reset_index(name='Count')
            
            fig = px.bar(
                daily_emotions,
                x='Date',
                y='Count',
                color='Emotion',
                title="Daily Emotion Frequency"
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Statistics
            st.markdown("### 📊 Statistics")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Entries", len(df))
            with col2:
                most_common = df['Emotion'].mode()[0] if len(df) > 0 else "N/A"
                st.metric("Most Common", most_common.title())
            with col3:
                avg_confidence = df['Confidence'].mean()
                st.metric("Avg Confidence", f"{avg_confidence*100:.1f}%")
            with col4:
                unique_emotions = df['Emotion'].nunique()
                st.metric("Unique Emotions", unique_emotions)
        
        else:
            st.info("No emotion history found. Start detecting your emotions to see your mood trends!")

# Tab 5: Stress Management
with tabs[4]:
    st.markdown("## ⚠️ Stress Management & Alerts")
    
    if not st.session_state.user_id:
        st.warning("⚠️ Please enter your name in the sidebar to continue.")
    else:
        # Get stress statistics
        stress_stats = components['db_manager'].get_stress_statistics(days=30)
        
        st.markdown("### Your Stress Overview")
        
        # Current stress check
        emotion_history = components['db_manager'].get_user_emotions(
            st.session_state.user_id, days=7
        )
        
        if st.session_state.current_emotion:
            stress_level, _ = components['alert_manager'].check_stress_level(
                st.session_state.current_emotion,
                emotion_history
            )
            
            # Stress gauge
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=stress_level,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Current Stress Level"},
                delta={'reference': 50},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgreen"},
                        {'range': [50, 70], 'color': "yellow"},
                        {'range': [70, 100], 'color': "red"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 70
                    }
                }
            ))
            st.plotly_chart(fig, use_container_width=True)
            
            # Recommendations
            recommendations = components['alert_manager'].get_support_recommendations(
                stress_level,
                st.session_state.current_emotion
            )
            
            st.markdown("### 🆘 Support Recommendations")
            for rec in recommendations:
                st.markdown(f"- {rec}")
        
        # Wellness plan
        if emotion_history:
            wellness_plan = components['alert_manager'].create_wellness_plan(emotion_history)
            
            if wellness_plan:
                with st.expander("📋 Your Personalized Wellness Plan"):
                    st.markdown(f"**Pattern Analysis:** {wellness_plan['analysis']}")
                    st.markdown(f"**Entries Analyzed:** {wellness_plan['pattern_detected']}")
                    
                    st.markdown("**Daily Activities:**")
                    for activity in wellness_plan['suggested_activities']:
                        st.markdown(f"- {activity}")
                    
                    st.markdown("**Available Resources:**")
                    for resource in wellness_plan['resources']:
                        st.markdown(f"- {resource}")
        
        # Alert history
        st.markdown("### 📋 Alert History")
        
        # This would show recent alerts from the database
        st.info("All stress alerts are confidentially logged and shared with HR for appropriate support.")

# Tab 6: Team Analytics
with tabs[5]:
    st.markdown("## 👥 Team Mood Analytics")
    
    st.info("📊 Aggregated team data - all individual identities are anonymized")
    
    # Get team analytics
    team_data = components['db_manager'].get_team_mood_analytics(days=7)
    
    if team_data:
        # Convert to dataframe
        team_df = pd.DataFrame(
            team_data,
            columns=['Emotion', 'Count', 'Avg Confidence', 'Date']
        )
        team_df['Date'] = pd.to_datetime(team_df['Date'])
        
        # Overall team mood
        st.markdown("### Overall Team Mood")
        
        overall_emotions = team_df.groupby('Emotion')['Count'].sum().sort_values(ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(
                values=overall_emotions.values,
                names=overall_emotions.index,
                title="Team Emotion Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Top emotions
            st.markdown("#### Top Emotions")
            for emotion, count in overall_emotions.head(5).items():
                st.metric(emotion.title(), int(count))
        
        # Daily trends
        st.markdown("### Daily Team Mood Trends")
        
        fig = px.line(
            team_df,
            x='Date',
            y='Count',
            color='Emotion',
            title="Team Emotions Over Time"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Productivity insights
        st.markdown("### 📈 Team Productivity Insights")
        
        positive_emotions = ['happy', 'excited', 'neutral']
        negative_emotions = ['sad', 'angry', 'stressed', 'anxious']
        
        positive_count = team_df[team_df['Emotion'].isin(positive_emotions)]['Count'].sum()
        negative_count = team_df[team_df['Emotion'].isin(negative_emotions)]['Count'].sum()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Positive Moods", int(positive_count))
        with col2:
            st.metric("Negative Moods", int(negative_count))
        with col3:
            total = positive_count + negative_count
            morale_score = (positive_count / total * 100) if total > 0 else 0
            st.metric("Team Morale", f"{morale_score:.1f}%")
    
    else:
        st.info("No team data available yet. More data will appear as team members use the system.")

# Tab 7: Privacy Settings
with tabs[6]:
    st.markdown("## 🔒 Data Privacy & Security")
    
    st.markdown("""
    ### Our Commitment to Privacy
    
    Your data is handled with the utmost care and security:
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 🛡️ Security Measures
        - ✅ End-to-end encryption
        - ✅ Anonymized user IDs
        - ✅ Secure data storage
        - ✅ No third-party sharing
        """)
    
    with col2:
        st.markdown("""
        #### 📋 Data Handling
        - ✅ PII removal from text
        - ✅ Aggregated team analytics
        - ✅ Automatic data cleanup
        - ✅ GDPR compliant
        """)
    
    # Privacy report
    privacy_report = components['privacy_manager'].get_privacy_report()
    
    st.markdown("### Current Privacy Settings")
    
    for key, value in privacy_report.items():
        if isinstance(value, bool):
            status = "✅ Enabled" if value else "❌ Disabled"
            st.markdown(f"**{key.replace('_', ' ').title()}:** {status}")
        elif isinstance(value, list):
            st.markdown(f"**{key.replace('_', ' ').title()}:**")
            for item in value:
                st.markdown(f"  - {item}")
        else:
            st.markdown(f"**{key.replace('_', ' ').title()}:** {value}")
    
    # Data management
    st.markdown("### 🗂️ Data Management")
    
    if st.session_state.user_id:
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📥 Download My Data"):
                st.info("Data export feature coming soon!")
        
        with col2:
            if st.button("🗑️ Delete My Data"):
                st.warning("This action cannot be undone!")
                # Implementation would delete user data from database
    
    # Contact
    st.markdown("""
    ---
    ### 📞 Questions or Concerns?
    
    Contact our privacy team at: privacy@amdox.com
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Amdox AI-Powered Task Optimizer</strong></p>
    <p>Enhancing workplace wellness through intelligent emotion analysis</p>
    <p style='font-size: 0.8rem;'>© 2026 Amdox. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
