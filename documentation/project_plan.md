# Coach Frank - Skateboarding Coach App

## Overview
An AI-powered skateboarding coach that provides personalized tips, trick analysis, and guidance through a conversational interface. Users can chat with "Coach Frank" and send photos of their skateboarding for analysis.

## Development Approach

**Phase 1: Prototype with Dummy Data (Current)**
- ✅ Build complete UI and functionality without database
- ✅ Use in-memory data structures (Python dicts/lists) for conversations and messages
- ✅ Start Flask app directly from terminal: **`python app.py`** or **`flask run`**
- ✅ No Docker, no PostgreSQL, no complex setup
- ✅ Focus on getting the core experience working quickly

**Phase 2: Add Database (Later)**
- Migrate from dummy data to PostgreSQL
- Add Flask-SQLAlchemy and proper models
- Set up Docker for database

**Key Benefits of Phase 1 Approach:**
- Get working prototype fast (1-2 days)
- Test UI/UX without database complexity
- Easy to iterate and change
- Simple to run: just `python app.py`

## Tech Stack

### Backend (Phase 1 - Prototype)
- **Python** with **Flask** (web framework)
- **Flask-Login** for session management
- **Jinja2** templates for server-side rendering (built into Flask)
- **In-memory data storage** (Python dicts/lists) - no database yet
- **OpenAI API** (GPT-5 for text and image analysis)
- **Werkzeug** for password hashing (built into Flask)
- Direct terminal startup: `python app.py`

### Backend (Phase 2 - Production)
- Add **PostgreSQL** for data persistence
- Add **SQLAlchemy** with **Flask-SQLAlchemy**
- Add **Flask-Migrate** for database migrations
- Add **Docker** for PostgreSQL

### Frontend
- **Jinja2 templates** for server-side rendering (built into Flask)
- **Vanilla JavaScript** for client-side interactivity
- **TailwindCSS** (via CDN or built) for styling
- **Fetch API** for AJAX calls to backend
- **Flask sessions** for authentication (server-side sessions)

### Infrastructure (Phase 1)
- Run Flask directly from terminal: `python app.py`
- No Docker needed yet

### Infrastructure (Phase 2)
- **Docker** for PostgreSQL
- **Docker Compose** for local dev environment
- **Gunicorn** or **uWSGI** for production WSGI server

## Data Structure

### Phase 1: In-Memory Data (Dummy Data)

**Global dictionaries in Python:**

```python
# In-memory storage (app.py or data.py)
users = {
    'user123': {
        'id': 'user123',
        'email': 'demo@example.com',
        'password_hash': '...',  # hashed password
        'name': 'Demo User'
    }
}

conversations = {
    'conv1': {
        'id': 'conv1',
        'user_id': 'user123',
        'title': 'Kickflip Tips',
        'created_at': '2025-11-01T10:00:00'
    }
}

messages = {
    'conv1': [
        {
            'id': 'msg1',
            'role': 'user',
            'content': 'How do I land a kickflip?',
            'created_at': '2025-11-01T10:00:00'
        },
        {
            'id': 'msg2',
            'role': 'assistant',
            'content': 'Hey! Let me break down the kickflip...',
            'created_at': '2025-11-01T10:00:05'
        }
    ]
}
```

### Phase 2: Database Schema (PostgreSQL)

#### `users`
- `id` (UUID, PK)
- `email` (VARCHAR, unique)
- `password_hash` (VARCHAR)
- `name` (VARCHAR)
- `is_active` (BOOLEAN, default: true)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)
- `last_login` (TIMESTAMP, nullable)

#### `conversations`
- `id` (UUID, PK)
- `user_id` (UUID, FK -> users)
- `title` (VARCHAR) - auto-generated from first message
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)
- `is_archived` (BOOLEAN, default: false)

#### `messages`
- `id` (UUID, PK)
- `conversation_id` (UUID, FK -> conversations)
- `role` (ENUM: 'user', 'assistant')
- `content` (TEXT)
- `image_url` (VARCHAR, nullable) - for photos
- `tokens_used` (INTEGER) - track API usage
- `created_at` (TIMESTAMP)

#### `images`
- `id` (UUID, PK)
- `message_id` (UUID, FK -> messages)
- `file_path` (VARCHAR) - local storage path
- `file_size` (INTEGER)
- `mime_type` (VARCHAR)
- `analysis_result` (JSONB, nullable) - structured analysis data
- `created_at` (TIMESTAMP)

## Flask Routes

### Page Routes (Server-Side Rendered)
- `GET /` - Landing page (Jinja2 template)
- `GET /signup` - Signup page (Jinja2 template)
- `GET /login` - Login page (Jinja2 template)
- `GET /dashboard` - Dashboard with chat (Jinja2 template, login required)
- `GET /logout` - Logout and redirect

### API Routes (AJAX endpoints)

#### Authentication
- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/login` - Login and create session
- `POST /api/auth/logout` - Logout (clear session)

#### Conversations
- `POST /api/conversations` - Create new conversation
- `GET /api/conversations` - List all conversations for user (JSON)
- `GET /api/conversations/<id>` - Get conversation with messages (JSON)
- `DELETE /api/conversations/<id>` - Delete conversation
- `PATCH /api/conversations/<id>` - Update conversation (e.g., archive)

#### Messages
- `POST /api/conversations/<id>/messages` - Send message (text + optional image)
- `GET /api/conversations/<id>/messages` - Get messages (paginated, JSON)

#### Images
- `POST /api/images/upload` - Upload image
- `GET /api/images/<id>` - Retrieve image

## Project Structure (Phase 1 - Prototype)

```
coach-frank/
├── app.py                      # Flask app entry point + routes
├── data.py                     # In-memory dummy data (users, conversations, messages)
├── requirements.txt            # Python dependencies (minimal for now)
├── .env                        # Environment variables
├── services/
│   ├── __init__.py
│   └── openai_service.py       # OpenAI API integration
├── templates/                  # Jinja2 templates
│   ├── base.html               # Base template
│   ├── index.html              # Landing page
│   ├── signup.html             # Signup page
│   ├── login.html              # Login page
│   └── dashboard.html          # Dashboard with chat
├── static/
│   ├── css/
│   │   └── styles.css          # Custom CSS (if needed)
│   ├── js/
│   │   ├── dashboard.js        # Dashboard logic
│   │   └── chat.js             # Chat functionality
│   └── images/                 # Static assets
└── uploads/                    # User uploaded images (optional)
```

**Note:** For Phase 1, we keep it simple:
- All routes in `app.py` (no separate routes folder)
- Data in `data.py` (no models folder)
- Focus on getting it working quickly

## Project Structure (Phase 2 - Production)

```
coach-frank/
├── app.py                      # Flask app entry point
├── config.py                   # Configuration
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── docker-compose.yml          # Docker setup
├── models/
│   ├── __init__.py
│   ├── user.py                 # User model
│   ├── conversation.py         # Conversation model
│   ├── message.py              # Message model
│   └── image.py                # Image model
├── routes/
│   ├── __init__.py
│   ├── pages.py                # Page routes
│   ├── auth.py                 # Auth routes
│   ├── conversations.py        # Conversation routes
│   └── messages.py             # Message routes
├── services/
│   ├── __init__.py
│   ├── openai_service.py       # OpenAI service
│   └── image_service.py        # Image handling
├── templates/                  # Jinja2 templates
│   └── ...
├── static/                     # Static files
│   └── ...
└── uploads/                    # User uploaded images
```

## User Flow

1. **Landing Page** (`/`) - User arrives, sees hero and features (SSR)
2. **Signup** (`/signup`) - User creates account (SSR form)
3. **Login** (`/login`) - Existing user logs in (SSR form)
4. **Dashboard** (`/dashboard`) - Protected route, shows chat interface (SSR)
   - Sidebar: List of conversations + "New Chat" button
   - Main area: Active chat or empty state prompting to start
   - Vanilla JS handles dynamic chat updates via AJAX
5. **Chat** - Within dashboard, user sends messages and images to Coach Frank

## Architecture Approach

**Server-Side Rendering (SSR) with Flask + Jinja2:**
- Initial page load: Flask renders full HTML with Jinja2 templates
- User sees complete page immediately (SEO friendly, fast initial load)
- Tailwind classes applied for styling

**Client-Side Interactivity with Vanilla JS:**
- After page load, vanilla JavaScript adds dynamic behavior
- AJAX calls (Fetch API) to Flask API endpoints for chat messages
- DOM manipulation for updating chat in real-time
- No page refreshes needed for chat interactions

**Why This Approach:**
- Simple, no complex build tools (or use Tailwind CLI for production)
- Fast initial page loads (SSR)
- Progressive enhancement (works without JS for basic forms)
- Easy to understand and maintain
- TailwindCSS provides modern styling without custom CSS

**TailwindCSS Setup Options:**
1. **CDN (Quick start):** Include Tailwind via CDN in base.html
2. **Build process (Production):** Use Tailwind CLI to generate optimized CSS

## Example Code Pattern (Phase 1)

**Flask Route (app.py):**
```python
from flask import render_template
from flask_login import login_required, current_user
from data import conversations, messages

@app.route('/dashboard')
@login_required
def dashboard():
    # Get conversations for current user from in-memory dict
    user_conversations = [
        conv for conv in conversations.values() 
        if conv['user_id'] == current_user.id
    ]
    return render_template('dashboard.html', conversations=user_conversations)
```

**Jinja2 Template (templates/dashboard.html):**
```html
{% extends "base.html" %}
{% block content %}
<div class="flex h-screen">
    <!-- Sidebar with conversations -->
    <div class="w-64 bg-gray-800">
        {% for conv in conversations %}
        <div class="p-4">{{ conv.title }}</div>
        {% endfor %}
    </div>
    <!-- Chat area -->
    <div id="chat-area" class="flex-1"></div>
</div>
{% endblock %}
```

**Vanilla JS (static/js/chat.js):**
```javascript
// Send message via AJAX
async function sendMessage(conversationId, content) {
    const response = await fetch(`/api/conversations/${conversationId}/messages`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({content})
    });
    const data = await response.json();
    appendMessage(data);
}
```

## Core Features

### 1. Landing Page
- Hero section with Coach Frank branding
- Feature highlights (AI analysis, trick tips, progress tracking)
- Clear CTA buttons for Signup/Login
- Modern, skateboarding-themed design
- Mobile responsive

### 2. Authentication
- Signup form (email, password, name)
- Login form (email, password)
- Password hashing (Werkzeug)
- Flask-Login for session management
- Protected routes with @login_required decorator
- Server-side sessions (secure, httponly cookies)

### 3. Dashboard
- Sidebar with conversation list
- Main chat interface area
- "New Chat" button to start fresh conversation
- User profile/settings dropdown
- Logout functionality

### 4. Chat Interface
- Server-side rendered initial state
- Dynamic updates with vanilla JavaScript
- AJAX calls for sending/receiving messages
- Image upload and preview
- Coach Frank personality/avatar
- Message history scrolling

### 5. Image Analysis
- Upload photos of tricks
- OpenAI Vision API analyzes:
  - Body position
  - Board position
  - Trick identification
  - Common mistakes
  - Improvement suggestions

### 6. Conversation Management
- Multiple conversations per user
- Auto-generate conversation titles
- Archive/delete conversations
- Search through conversations

### 7. Coach Frank Personality
- Custom system prompt with Coach Frank persona
- Skateboarding expertise
- Encouraging but direct coaching style
- Reference to classic tricks and skateboarding culture

## Implementation Phases

### Phase 1: Prototype with Dummy Data (Current - Week 1-2)

#### Step 1: Setup & Dummy Data
- [ ] Create Flask project structure (app.py, data.py, templates/, static/)
- [ ] Create requirements.txt with Flask, OpenAI, python-dotenv
- [ ] Set up .env file (OPENAI_API_KEY, SECRET_KEY)
- [ ] Create data.py with dummy users, conversations, messages
- [ ] Basic Flask app with hello world route

#### Step 2: Templates & Authentication
- [ ] Set up Flask-Login with in-memory user store
- [ ] Create base.html with TailwindCSS CDN
- [ ] Build landing page (index.html)
- [ ] Build signup/login pages (no real signup, just login with demo user)
- [ ] Implement login route that checks against dummy data
- [ ] Add logout route
- [ ] Protected dashboard route with @login_required

#### Step 3: Dashboard & Chat UI
- [ ] Create dashboard.html with sidebar and chat area
- [ ] Populate sidebar with dummy conversations from data.py
- [ ] Build chat message display (render existing messages)
- [ ] Add "New Chat" button functionality
- [ ] Style everything with TailwindCSS

#### Step 4: OpenAI Integration
- [ ] Create services/openai_service.py
- [ ] Install openai package
- [ ] Create Coach Frank system prompt
- [ ] Build API route POST /api/conversations/<id>/messages
- [ ] Implement text message generation
- [ ] Append AI response to in-memory messages dict
- [ ] Test sending messages and getting responses

#### Step 5: Dynamic Chat with JavaScript
- [ ] Create static/js/chat.js
- [ ] Write function to send message via Fetch API
- [ ] Write function to append message to chat UI
- [ ] Handle loading state while waiting for AI response
- [ ] Make chat scrollable and auto-scroll to bottom
- [ ] Add error handling for API failures

#### Step 6: Polish & Features
- [ ] Better styling with TailwindCSS
- [ ] Add conversation switching in sidebar
- [ ] "New Chat" creates new conversation in dummy data
- [ ] Image upload support (optional for Phase 1)
- [ ] Better error messages
- [ ] Loading indicators

### Phase 2: Database Migration (Later - Week 3-4)
- [ ] Set up PostgreSQL with Docker
- [ ] Create SQLAlchemy models (User, Conversation, Message, Image)
- [ ] Set up Flask-SQLAlchemy and Flask-Migrate
- [ ] Migrate data from in-memory to database
- [ ] Update all routes to use database instead of dummy data
- [ ] Add proper signup functionality
- [ ] Add database migrations

### Phase 3: Production Ready (Week 4+)
- [ ] CSRF protection (Flask-WTF)
- [ ] Rate limiting with Flask-Limiter
- [ ] Better error pages (404, 500 templates)
- [ ] Image upload and storage
- [ ] Conversation title auto-generation
- [ ] Search functionality
- [ ] Analytics/usage tracking
- [ ] Email verification (optional)
- [ ] Password reset flow (optional)

## System Prompt for Coach Frank

```
You are Coach Frank, a legendary skateboarding coach from the underground skate scene. 
You're knowledgeable, experienced, and passionate about helping skaters improve. 
You give practical, actionable advice based on years of experience. You recognize 
tricks, diagnose problems, and suggest specific improvements. You're encouraging 
but keep it real - if something looks off, you say it. You use skateboarding 
terminology naturally and reference classic tricks and techniques.

When analyzing photos:
- Identify the trick being attempted
- Assess body position, foot placement, board control
- Point out what's working and what needs improvement
- Give specific, actionable next steps
- Encourage progression while being realistic

Keep responses conversational, supportive, and focused on helping the skater improve.
```

## Key Technical Considerations

### OpenAI API Usage
- Use GPT-5 for both text conversations and image analysis
- Implement token tracking to monitor costs
- Add retry logic for API failures
- Consider response streaming for better UX

### Image Storage (Phase 1: Optional, Phase 2+: Full Implementation)
- Store images locally initially (can move to S3/cloud later)
- Generate unique filenames (UUID)
- Validate file types (jpg, png, webp)
- Set max file size (5MB recommended)
- Consider image compression

### Database Optimization (Phase 2+)
- Index conversation_id in messages table
- Index user_id in conversations table
- Consider pagination for message history
- Use JSONB for flexible analysis data storage

### Security
- Validate all file uploads
- Sanitize user inputs
- Rate limit routes (Flask-Limiter)
- CSRF protection for forms (Flask-WTF or manual)
- Secure session cookies (httponly, secure, samesite)
- Environment variables for secrets
- Input validation on all forms

## Environment Variables

### Phase 1 (.env)
```
OPENAI_API_KEY=sk-...
SECRET_KEY=your-secret-key-here-change-in-production
FLASK_ENV=development
```

### Phase 2 (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/coach_frank
OPENAI_API_KEY=sk-...
SECRET_KEY=your-secret-key-here-change-in-production
FLASK_ENV=development
UPLOAD_DIR=./uploads
MAX_UPLOAD_SIZE=5242880
```

## Python Dependencies

### Phase 1 (requirements.txt)
```
Flask==3.0.0
Flask-Login==0.6.3
python-dotenv==1.0.0
openai==1.3.0
```

### Phase 2 (requirements.txt)
```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-Migrate==4.0.5
Flask-Login==0.6.3
Flask-CORS==4.0.0
Flask-Limiter==3.5.0
Flask-WTF==1.2.1
psycopg2-binary==2.9.9
python-dotenv==1.0.0
openai==1.3.0
Pillow==10.1.0
gunicorn==21.2.0
```

## Quick Start (Phase 1)

### 1. Setup
```bash
# Create project structure
mkdir coach-frank && cd coach-frank
mkdir templates static static/js static/css static/images services

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install Flask Flask-Login python-dotenv openai

# Create .env file
echo "OPENAI_API_KEY=your-key-here" > .env
echo "SECRET_KEY=dev-secret-key" >> .env
echo "FLASK_ENV=development" >> .env
```

### 2. Create Files
- `app.py` - Main Flask application with all routes
- `data.py` - Dummy data (users, conversations, messages)
- `services/openai_service.py` - OpenAI integration
- `templates/base.html` - Base template with TailwindCSS
- `templates/index.html` - Landing page
- `templates/login.html` - Login page
- `templates/dashboard.html` - Dashboard with chat
- `static/js/chat.js` - Chat functionality

### 3. Run
```bash
python app.py
# or
flask run
```

Visit http://localhost:5000

### Demo Credentials (hardcoded in data.py)
- Email: demo@example.com
- Password: password123

## Summary: Phase 1 Implementation

**What We're Building:**
- Flask web app with Jinja2 templates
- Landing page, login page, and dashboard with chat
- OpenAI integration for Coach Frank responses
- Vanilla JavaScript for dynamic chat updates
- TailwindCSS for styling

**What We're NOT Building (Yet):**
- ❌ No PostgreSQL database
- ❌ No Docker
- ❌ No real user signup (just hardcoded demo user)
- ❌ No image uploads (optional in Phase 1)
- ❌ No persistent storage (data resets on restart)

**How to Run:**
```bash
cd coach-frank
source venv/bin/activate  # activate virtual environment
python app.py  # start Flask server
```

**Data Storage:**
All data lives in Python dictionaries in `data.py`:
- `users = {...}` - Demo user(s)
- `conversations = {...}` - Conversation threads
- `messages = {...}` - Chat messages

When you restart the app, all conversations reset to the initial dummy data.

**Next Phase:**
Once Phase 1 is working and you're happy with the UI/UX, we'll migrate to PostgreSQL for persistent storage.

