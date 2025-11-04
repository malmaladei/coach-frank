# 🛹 Coach Frank - AI Skateboarding Coach

An AI-powered skateboarding coach that provides personalized tips, trick analysis, and guidance through a conversational interface.

## Phase 1: Prototype with Dummy Data

This is a working prototype that uses in-memory data (no database). Perfect for testing the UI/UX and core functionality!

## Features

- 💬 **Chat with Coach Frank** - Get personalized skateboarding advice
- 📝 **Multiple Conversations** - Keep track of different topics
- 🎨 **Beautiful UI** - Modern design with TailwindCSS
- 🚀 **Fast Setup** - No Docker, no database, just Python

## Quick Start

### 1. Setup Virtual Environment

```bash
cd coach-frank

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create .env File

Create a `.env` file in the root directory:

```bash
OPENAI_API_KEY=your-openai-api-key-here
SECRET_KEY=dev-secret-key-change-in-production
FLASK_ENV=development
```

**Important:** You need an OpenAI API key. Get one at https://platform.openai.com/api-keys

### 4. Run the App

```bash
python app.py
```

The app will start on http://localhost:5000

### 5. Login

Use these demo credentials:
- **Email:** demo@example.com
- **Password:** password123

## Project Structure

```
coach-frank/
├── app.py                      # Flask app with all routes
├── data.py                     # In-memory dummy data
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create this)
├── services/
│   └── openai_service.py       # OpenAI integration
├── templates/                  # Jinja2 templates
│   ├── base.html
│   ├── index.html              # Landing page
│   ├── login.html
│   ├── dashboard.html          # Chat interface
│   ├── 404.html
│   └── 500.html
└── static/
    └── js/
        └── chat.js             # Dynamic chat functionality
```

## How It Works

1. **Login** - Uses Flask-Login with session-based authentication
2. **Data Storage** - All data lives in Python dictionaries in `data.py`
3. **Chat** - Sends messages to OpenAI API and displays responses
4. **Dynamic Updates** - Vanilla JavaScript handles real-time chat updates

## Important Notes

⚠️ **Data is NOT persistent** - All conversations reset when you restart the app

⚠️ **Demo user only** - Signup doesn't work yet (Phase 1 limitation)

⚠️ **No database** - This is intentional for Phase 1 to keep things simple

## What's Next (Phase 2)

- Add PostgreSQL database for persistent storage
- Real user signup functionality
- Image upload and analysis
- Docker setup
- Better error handling

## Troubleshooting

### "Module not found" errors
```bash
# Make sure you're in the virtual environment
source venv/bin/activate
pip install -r requirements.txt
```

### "OpenAI API key not found"
- Make sure you created the `.env` file
- Check that `OPENAI_API_KEY` is set correctly

### App won't start
- Check Python version (needs Python 3.8+)
- Make sure port 5000 is not in use
- Check the terminal for error messages

## Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Stop the app
# Press CTRL+C in the terminal
```

## Tech Stack

- **Backend:** Flask, Flask-Login
- **Frontend:** Jinja2 templates, Vanilla JavaScript, TailwindCSS
- **AI:** OpenAI API (GPT-4)
- **Data:** In-memory Python dictionaries (Phase 1)

## License

Built for skaters, by skaters. 🛹

