# 🚀 Quick Setup Guide

Follow these steps to get Coach Frank running in 5 minutes!

## Step 1: Navigate to Project

```bash
cd /Users/pmwh/a-decaid-academy-demos/coach-frank
```

## Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- Flask-Login (authentication)
- python-dotenv (environment variables)
- openai (AI integration)

## Step 4: Create .env File

Create a file named `.env` in the project root:

```bash
touch .env
```

Add this content (replace with your OpenAI API key):

```
OPENAI_API_KEY=sk-your-actual-api-key-here
SECRET_KEY=dev-secret-key-change-in-production
FLASK_ENV=development
```

**Where to get OpenAI API Key:**
1. Go to https://platform.openai.com/api-keys
2. Sign up or login
3. Create a new API key
4. Copy and paste it into your .env file

## Step 5: Run the App

```bash
python app.py
```

You should see:

```
==================================================
🛹 COACH FRANK - SKATEBOARDING COACH 🛹
==================================================
Running on: http://localhost:5000

Demo Login Credentials:
  Email: demo@example.com
  Password: password123

Press CTRL+C to stop the server
==================================================
```

## Step 6: Open Browser

Open your browser and go to:
```
http://localhost:5000
```

## Step 7: Login

Click "Login" and use:
- **Email:** demo@example.com
- **Password:** password123

## Step 8: Start Chatting!

You'll see the dashboard with:
- Sidebar with existing conversations
- Chat area with Coach Frank
- "New Chat" button to start fresh conversations

Type your skateboarding questions and Coach Frank will respond!

## Testing the App

Try these messages to Coach Frank:
- "How do I improve my ollies?"
- "What's the best way to learn kickflips?"
- "I'm having trouble landing my tricks, any tips?"
- "How do I get more pop on my board?"

## Stopping the App

Press `CTRL+C` in the terminal to stop the server.

## Restarting the App

```bash
# Make sure you're in the virtual environment
source venv/bin/activate

# Run the app
python app.py
```

## Troubleshooting

### "No module named 'flask'"
You forgot to activate the virtual environment:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "OPENAI_API_KEY not found"
Make sure you created the `.env` file with your API key.

### Port 5000 already in use
Change the port in `app.py` (last line):
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### Conversations disappear after restart
This is normal in Phase 1! Data is stored in memory and resets on restart.
In Phase 2, we'll add a database for persistent storage.

## What You Built

✅ Flask web application
✅ Beautiful landing page
✅ Login system with authentication
✅ Dashboard with chat interface
✅ OpenAI integration for Coach Frank AI
✅ Multiple conversation threads
✅ Real-time chat updates with vanilla JavaScript
✅ Modern UI with TailwindCSS

## Next Steps

Once you're comfortable with Phase 1, check out `documentation/project_plan.md` for Phase 2, which adds:
- PostgreSQL database
- Persistent storage
- Real user signup
- Image upload and analysis
- Docker setup

Enjoy chatting with Coach Frank! 🛹

