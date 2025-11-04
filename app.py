"""
Coach Frank - Skateboarding Coach App
Phase 1: Prototype with dummy data
"""
import os
from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from dotenv import load_dotenv

# Import database functions
from database import (
    get_user_by_id,
    get_user_by_email, 
    create_user,
    get_user_conversations, 
    get_conversation_by_id,
    get_conversation_messages,
    add_message,
    create_conversation,
    delete_conversation,
    test_connection
)

# Import OpenAI service
from services.openai_service import generate_coach_response

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


# User class for Flask-Login
class User(UserMixin):
    def __init__(self, user_dict):
        self.id = user_dict['id']
        self.email = user_dict['email']
        self.name = user_dict['name']
        self.password_hash = user_dict['password_hash']


@login_manager.user_loader
def load_user(user_id):
    """Load user for Flask-Login"""
    user_dict = get_user_by_id(user_id)
    if user_dict:
        return User(user_dict)
    return None


# ==================== PAGE ROUTES (Server-Side Rendered) ====================

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page and handler"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Find user by email
        user_dict = get_user_by_email(email)
        
        if user_dict and check_password_hash(user_dict['password_hash'], password):
            # Login successful
            user = User(user_dict)
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            # Login failed
            return render_template('login.html', error='Invalid email or password')
    
    return render_template('login.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """Signup page and handler"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        name = request.form.get('name')
        
        # Validate inputs
        if not email or not password or not name:
            return render_template('signup.html', error='All fields are required')
        
        # Check if user already exists
        existing_user = get_user_by_email(email)
        if existing_user:
            return render_template('signup.html', error='Email already registered')
        
        # Create new user
        password_hash = generate_password_hash(password)
        try:
            user_dict = create_user(email, password_hash, name)
            
            # Auto-login after signup
            user = User(user_dict)
            login_user(user)
            return redirect(url_for('dashboard'))
        except Exception as e:
            return render_template('signup.html', error='Error creating account. Please try again.')
    
    return render_template('signup.html')


@app.route('/logout')
@login_required
def logout():
    """Logout handler"""
    logout_user()
    return redirect(url_for('index'))


@app.route('/dashboard')
@app.route('/dashboard/<conversation_id>')
@login_required
def dashboard(conversation_id=None):
    """Dashboard with chat interface"""
    # Get user's conversations
    user_convs = get_user_conversations(current_user.id)
    
    # Sort by created_at (most recent first)
    user_convs = sorted(user_convs, key=lambda x: x['created_at'], reverse=True)
    
    # Get messages for selected conversation
    selected_messages = []
    selected_conv = None
    
    if conversation_id:
        selected_conv = get_conversation_by_id(conversation_id)
        if selected_conv and selected_conv['user_id'] == current_user.id:
            selected_messages = get_conversation_messages(conversation_id)
    elif user_convs:
        # Default to first conversation
        selected_conv = user_convs[0]
        selected_messages = get_conversation_messages(selected_conv['id'])
    
    return render_template(
        'dashboard.html',
        conversations=user_convs,
        selected_conversation=selected_conv,
        messages=selected_messages
    )


# ==================== API ROUTES (AJAX endpoints) ====================

@app.route('/api/conversations', methods=['POST'])
@login_required
def create_new_conversation():
    """Create a new conversation"""
    data = request.get_json()
    title = data.get('title', 'New Chat')
    
    conversation = create_conversation(current_user.id, title)
    
    return jsonify(conversation), 201


@app.route('/api/conversations/<conversation_id>/messages', methods=['GET'])
@login_required
def get_messages(conversation_id):
    """Get messages for a conversation"""
    # Verify user owns this conversation
    conv = get_conversation_by_id(conversation_id)
    if not conv or conv['user_id'] != current_user.id:
        return jsonify({'error': 'Conversation not found'}), 404
    
    msgs = get_conversation_messages(conversation_id)
    return jsonify(msgs)


@app.route('/api/conversations/<conversation_id>/messages', methods=['POST'])
@login_required
def send_message(conversation_id):
    """Send a message and get Coach Frank's response"""
    # Verify user owns this conversation
    conv = get_conversation_by_id(conversation_id)
    if not conv or conv['user_id'] != current_user.id:
        return jsonify({'error': 'Conversation not found'}), 404
    
    data = request.get_json()
    user_message = data.get('content', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Message content is required'}), 400
    
    # Add user message to conversation
    user_msg = add_message(conversation_id, 'user', user_message)
    
    # Get conversation history for context
    conversation_history = get_conversation_messages(conversation_id)
    
    # Generate Coach Frank's response
    coach_response = generate_coach_response(conversation_history)
    
    # Add Coach Frank's response to conversation
    assistant_msg = add_message(conversation_id, 'assistant', coach_response)
    
    # Return both messages
    return jsonify({
        'user_message': user_msg,
        'assistant_message': assistant_msg
    })


@app.route('/api/conversations/<conversation_id>', methods=['DELETE'])
@login_required
def delete_conversation_route(conversation_id):
    """Delete a conversation"""
    conv = get_conversation_by_id(conversation_id)
    if not conv or conv['user_id'] != current_user.id:
        return jsonify({'error': 'Conversation not found'}), 404
    
    # Delete conversation (CASCADE will delete messages)
    success = delete_conversation(conversation_id)
    
    return jsonify({'success': success})


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(e):
    """404 error handler"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    """500 error handler"""
    return render_template('500.html'), 500


# ==================== RUN APP ====================

if __name__ == '__main__':
    print("=" * 50)
    print("🛹 COACH FRANK - SKATEBOARDING COACH 🛹")
    print("=" * 50)
    
    # Test database connection
    print("\n🔍 Testing database connection...")
    if test_connection():
        print("✅ Database connected successfully!")
    else:
        print("❌ Database connection failed! Make sure PostgreSQL is running.")
        print("   Run: docker-compose up -d")
        exit(1)
    
    print("\nRunning on: http://localhost:8001")
    print("\nDemo Login Credentials:")
    print("  Email: demo@example.com")
    print("  Password: password123")
    print("\nPress CTRL+C to stop the server")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=8001)

