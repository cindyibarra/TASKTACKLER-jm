import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import random

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .timer-display {
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
        color: #333;
        font-family: 'Courier New', monospace;
        margin: 2rem 0;
    }
    
    .motivation-quote {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        font-style: italic;
        font-size: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_paused' not in st.session_state:
    st.session_state.timer_paused = False
if 'current_streak' not in st.session_state:
    st.session_state.current_streak = 3

# Sample data
deadlines_data = {
    'Subject': ['System Fundamentals', 'Application Devt.', 'Rizal'],
    'Due Date': ['Oct 5, 2025', 'Oct 6, 2025', 'Oct 4, 2025'],
    'Status': ['Tomorrow', '2 days', 'Today']
}

study_history_data = {
    'Date': ['Sept 29', 'Oct 2', 'Oct 1'],
    'Subject': ['System Fundamentals', 'Application Devt.', 'Rizal'],
    'Hours': [4, 7, 2]
}

weekly_hours = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    'Hours': [4, 5, 6, 7, 8, 9, 10]
}

motivational_quotes = [
    "Believe in yourself! You are capable of amazing things when you put your mind to it.",
    "Every small step forward is progress worth celebrating.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "The only way to do great work is to love what you do.",
    "Don't watch the clock; do what it does. Keep going."
]

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="color: #333; margin: 0;">📊 Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak card
    st.markdown(f"""
    <div class="streak-card">
        <div style="font-size: 0.9rem; opacity: 0.9; margin-bottom: 0.5rem;">Current Streak</div>
        <div style="font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem;">{st.session_state.current_streak} Days</div>
        <div style="font-size: 1.5rem;">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    page = st.selectbox(
        "Main Menu",
        ["Dashboard", "AI Smart Calendar", "Focus Timer", "Motivation Zone"],
        index=0
    )

# Main content based on selected page
if page == "Dashboard":
    st.markdown("""
    <div class="main-header">
        <h1>📊 Dashboard</h1>
        <p>Welcome back, Jastine Mae Siega!</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("### 📅 Upcoming Deadlines")
        deadlines_df = pd.DataFrame(deadlines_data)
        for _, row in deadlines_df.iterrows():
            with st.container():
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.write(f"**{row['Subject']}**")
                    st.write(f"Due: {row['Due Date']}")
                with col_b:
                    if row['Status'] == 'Today':
                        st.error(row['Status'])
                    elif row['Status'] == 'Tomorrow':
                        st.warning(row['Status'])
                    else:
                        st.info(row['Status'])
                st.divider()
        
        # Study History
        st.markdown("### 📚 Study History")
        study_df = pd.DataFrame(study_history_data)
        st.dataframe(study_df, use_container_width=True)
    
    with col2:
        # Weekly Study Hours Chart
        st.markdown("### 📊 Weekly Study Hours")
        weekly_df = pd.DataFrame(weekly_hours)
        fig = px.bar(weekly_df, x='Day', y='Hours', 
                    color='Hours', 
                    color_continuous_scale='Blues')
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Quick Stats
        st.markdown("### 📈 Quick Stats")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Tasks Completed", "2", "1")
        with col_b:
            st.metric("Focus Rate", "87%", "5%")

elif page == "AI Smart Calendar":
    st.markdown("""
    <div class="main-header">
        <h1>📅 AI Smart Calendar</h1>
        <p>Your intelligent study scheduler</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Calendar
        st.markdown("### 📅 October 2025")
        
        # Simple calendar view
        calendar_data = []
        for day in range(1, 32):
            if day <= 31:  # October has 31 days
                calendar_data.append({
                    'Day': day,
                    'Has_Event': random.choice([True, False]),
                    'Event_Count': random.randint(0, 3) if random.choice([True, False]) else 0
                })
        
        # Create a grid layout for calendar
        cols = st.columns(7)
        day_names = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
        
        for i, day_name in enumerate(day_names):
            with cols[i]:
                st.write(f"**{day_name}**")
        
        # Calendar days
        for week in range(5):  # 5 weeks
            cols = st.columns(7)
            for day in range(7):
                day_num = week * 7 + day + 1
                if day_num <= 31:
                    with cols[day]:
                        if day_num == 3:  # Today
                            st.markdown(f"""
                            <div style="background: #667eea; color: white; padding: 0.5rem; 
                                        border-radius: 8px; text-align: center; font-weight: bold;">
                                {day_num}
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.write(f"{day_num}")
    
    with col2:
        # Today's Schedule
        st.markdown("### 📋 Today's Schedule")
        schedule = [
            ("10:00 AM", "System Fundamentals"),
            ("01:00 PM", "Application Making"),
            ("07:00 PM", "Rizal History"),
            ("09:00 PM", "Review & Planning")
        ]
        
        for time, task in schedule:
            with st.container():
                col_a, col_b = st.columns([1, 2])
                with col_a:
                    st.write(f"**{time}**")
                with col_b:
                    st.write(task)
                st.divider()

elif page == "Focus Timer":
    st.markdown("""
    <div class="main-header">
        <h1>⏱️ Focus Timer</h1>
        <p>Focus now, succeed later!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    
    st.markdown(f"""
    <div class="timer-display">{timer_display}</div>
    """, unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("▶️ Start", type="primary", use_container_width=True):
            st.session_state.timer_running = True
            st.session_state.timer_paused = False
    
    with col2:
        if st.button("⏸️ Pause", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_paused = True
    
    with col3:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_paused = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Timer logic
    if st.session_state.timer_running:
        time.sleep(1)
        if st.session_state.timer_time > 0:
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.balloons()
            st.success("🎉 Focus session completed!")
    
    # Timer settings
    st.markdown("### ⚙️ Timer Settings")
    new_time = st.slider("Set timer duration (minutes)", 5, 60, 25)
    if st.button("Apply Settings"):
        st.session_state.timer_time = new_time * 60
        st.rerun()

elif page == "Motivation Zone":
    st.markdown("""
    <div class="main-header">
        <h1>💪 Motivation Zone</h1>
        <p>Stay motivated and keep pushing forward!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Daily quote
    quote = random.choice(motivational_quotes)
    st.markdown(f"""
    <div class="motivation-quote">
        "{quote}"
        <br><br>
        <strong style="color: #667eea;">Daily Quote of the Day</strong>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak motivation
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); 
                color: white; padding: 2rem; border-radius: 15px; text-align: center; margin: 1rem 0;">
        <h3>Day {st.session_state.current_streak} Streak - Keep going! 🔥</h3>
        <p>You're building amazing habits!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats grid
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 2rem; font-weight: bold; color: #667eea; margin-bottom: 0.5rem;">2</div>
            <div style="color: #6c757d; font-weight: 600;">Tasks Completed</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 2rem; font-weight: bold; color: #667eea; margin-bottom: 0.5rem;">9</div>
            <div style="color: #6c757d; font-weight: 600;">Total Study Time</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 2rem; font-weight: bold; color: #667eea; margin-bottom: 0.5rem;">87%</div>
            <div style="color: #6c757d; font-weight: 600;">Focus Rate</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="stat-card">
            <div style="font-size: 2rem; font-weight: bold; color: #667eea; margin-bottom: 0.5rem;">12</div>
            <div style="color: #6c757d; font-weight: 600;">Goals Achieved</div>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6c757d; padding: 1rem;">
    <p>Task Tackler - Your Personal Study Assistant 📚</p>
</div>
""", unsafe_allow_html=True)
