# Task Tackler - Streamlit Version

A modern, interactive study management application built with Streamlit and Python. This is a web-based version of the original Task Tackler HTML application, featuring a beautiful UI and interactive components.

## Features

### 📊 Dashboard
- **Upcoming Deadlines**: Track your assignments and due dates
- **Study History**: View your study sessions and hours
- **Weekly Study Hours**: Interactive chart showing your weekly progress
- **Quick Stats**: Real-time metrics and achievements

### 📅 AI Smart Calendar
- **Interactive Calendar**: Monthly view with event indicators
- **Today's Schedule**: Detailed daily schedule
- **Smart Navigation**: Easy month-to-month browsing

### ⏱️ Focus Timer
- **Pomodoro Timer**: 25-minute focus sessions (customizable)
- **Timer Controls**: Start, pause, and reset functionality
- **Session Tracking**: Monitor your focus time
- **Customizable Duration**: Set timer from 5 to 60 minutes

### 💪 Motivation Zone
- **Daily Quotes**: Inspirational quotes to keep you motivated
- **Streak Tracking**: Monitor your study streak
- **Achievement Stats**: View your progress and accomplishments
- **Progress Visualization**: Beautiful charts and metrics

## Installation

1. **Clone or download the files**:
   ```bash
   # Make sure you have the following files:
   # - app.py
   # - requirements.txt
   # - README.md
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

## Usage

### Getting Started
1. Launch the application using `streamlit run app.py`
2. Use the sidebar navigation to switch between different sections
3. All features are interactive and responsive

### Dashboard
- View your upcoming deadlines with color-coded urgency
- Check your study history in the table format
- Monitor weekly study hours with the interactive chart
- Track your progress with quick stats

### Focus Timer
- Click "Start" to begin a focus session
- Use "Pause" to temporarily stop the timer
- Click "Reset" to return to the default 25-minute timer
- Adjust the duration using the slider in settings

### Calendar
- Navigate through months using the calendar view
- Check today's schedule in the right panel
- View upcoming events and deadlines

### Motivation Zone
- Get inspired with daily motivational quotes
- Track your study streak
- View your achievement statistics

## Customization

### Adding New Deadlines
Edit the `deadlines_data` dictionary in `app.py`:
```python
deadlines_data = {
    'Subject': ['Your Subject', 'Another Subject'],
    'Due Date': ['Date 1', 'Date 2'],
    'Status': ['Status 1', 'Status 2']
}
```

### Adding Study History
Update the `study_history_data` dictionary:
```python
study_history_data = {
    'Date': ['Date 1', 'Date 2'],
    'Subject': ['Subject 1', 'Subject 2'],
    'Hours': [hours1, hours2]
}
```

### Customizing Motivational Quotes
Add your own quotes to the `motivational_quotes` list:
```python
motivational_quotes = [
    "Your custom quote here",
    "Another inspiring message"
]
```

## Technical Details

- **Framework**: Streamlit
- **Data Visualization**: Plotly
- **Data Handling**: Pandas
- **Styling**: Custom CSS with Streamlit components
- **State Management**: Streamlit session state

## Requirements

- Python 3.7+
- Streamlit 1.28.0+
- Pandas 2.0.0+
- Plotly 5.15.0+

## Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Module not found**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Timer not working**:
   - Make sure you're using a modern browser
   - Check that JavaScript is enabled

## Features Comparison with HTML Version

| Feature | HTML Version | Streamlit Version |
|---------|-------------|-------------------|
| Dashboard | ✅ Static | ✅ Interactive |
| Calendar | ✅ JavaScript | ✅ Python-based |
| Timer | ✅ JavaScript | ✅ Streamlit state |
| Motivation | ✅ Static | ✅ Dynamic quotes |
| Data Management | ❌ Hardcoded | ✅ Easy to modify |
| Responsive Design | ✅ CSS | ✅ Streamlit responsive |
| Real-time Updates | ❌ Manual refresh | ✅ Auto-refresh |

## Contributing

Feel free to customize and extend this application:
- Add new features
- Improve the UI/UX
- Add data persistence
- Integrate with external APIs
- Add user authentication

## License

This project is open source and available under the MIT License.

---

**Happy Studying! 📚✨**
