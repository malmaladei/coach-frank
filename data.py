"""
In-memory dummy data for Phase 1 prototype
This data resets every time the app restarts
"""
from datetime import datetime
from werkzeug.security import generate_password_hash

# Demo users (password is "password123" for all)
users = {
    'user123': {
        'id': 'user123',
        'email': 'demo@example.com',
        'password_hash': generate_password_hash('password123'),
        'name': 'Demo User',
        'created_at': datetime.now().isoformat()
    }
}

# Conversations for the demo user
conversations = {
    'conv1': {
        'id': 'conv1',
        'user_id': 'user123',
        'title': 'Kickflip Tips',
        'created_at': '2025-11-01T10:00:00'
    },
    'conv2': {
        'id': 'conv2',
        'user_id': 'user123',
        'title': 'Ollie Technique',
        'created_at': '2025-11-01T09:00:00'
    }
}

# Messages organized by conversation_id
messages = {
    'conv1': [
        {
            'id': 'msg1',
            'conversation_id': 'conv1',
            'role': 'user',
            'content': 'How do I land a kickflip consistently?',
            'created_at': '2025-11-01T10:00:00'
        },
        {
            'id': 'msg2',
            'conversation_id': 'conv1',
            'role': 'assistant',
            'content': "Hey! Landing kickflips consistently is all about muscle memory and body positioning. Here's what you need to focus on:\n\n1. **Foot Placement**: Your front foot should be at a 45-degree angle, just below the bolts. Back foot on the tail, toes hanging off slightly.\n\n2. **The Pop**: Pop hard with your back foot. Don't hold back.\n\n3. **The Flick**: Slide your front foot up and OUT towards the nose corner. That diagonal flick is what spins the board.\n\n4. **Stay Centered**: Keep your shoulders aligned with the board. Most people rotate their shoulders and that throws them off.\n\n5. **Commit**: Watch the board complete the rotation, then stomp down with both feet over the bolts.\n\nPractice the flick motion while just standing on the ground first. Get that muscle memory down. Then take it to the board rolling slow. You got this!",
            'created_at': '2025-11-01T10:00:05'
        },
        {
            'id': 'msg3',
            'conversation_id': 'conv1',
            'role': 'user',
            'content': 'My board keeps flying away from me. What am I doing wrong?',
            'created_at': '2025-11-01T10:02:00'
        },
        {
            'id': 'msg4',
            'conversation_id': 'conv1',
            'role': 'assistant',
            'content': "Classic problem! If the board's flying away, you're probably doing one of these:\n\n1. **Leaning Back**: You're subconsciously leaning backwards when you pop. Keep your weight centered over the board.\n\n2. **Flicking Too Hard**: You might be kicking the board away instead of flicking it. The flick should be more of a slide and snap, not a kick.\n\n3. **Not Jumping Forward**: When the board's moving, you need to jump slightly forward to stay with it. Practice rolling slow and focus on jumping WITH the board, not just straight up.\n\nTry this: Do it stationary first. Get 10 good kickflips in a row standing still. Then do it rolling at walking speed. Gradually increase speed as you get more comfortable. Don't rush it!",
            'created_at': '2025-11-01T10:02:08'
        }
    ],
    'conv2': [
        {
            'id': 'msg5',
            'conversation_id': 'conv2',
            'role': 'user',
            'content': 'I want to learn to ollie higher. Any tips?',
            'created_at': '2025-11-01T09:00:00'
        },
        {
            'id': 'msg6',
            'conversation_id': 'conv2',
            'role': 'assistant',
            'content': "Want to boost that ollie height? Let's break it down:\n\n1. **Snap Harder**: The height starts with the pop. Snap that tail down HARD and fast. Use your ankle, not just your whole leg.\n\n2. **Suck Your Knees Up**: This is the secret! After you pop and slide, really bring your knees up to your chest. The board follows your feet.\n\n3. **Slide Timing**: Slide your front foot forward and UP right after the pop. Don't wait. The faster you slide, the higher you go.\n\n4. **Level It Out**: At the peak, push your front foot forward to level the board. This maximizes your height.\n\n5. **Jump Higher**: Sounds obvious, but jump like you're trying to touch the ceiling. The board can only go as high as your feet go.\n\nPractice ollies over progressively higher objects. Start with a stick, then a skateboard lying down, then a curb. Challenge yourself!",
            'created_at': '2025-11-01T09:00:07'
        }
    ]
}

def get_user_by_email(email):
    """Helper function to find user by email"""
    for user in users.values():
        if user['email'] == email:
            return user
    return None

def get_user_conversations(user_id):
    """Get all conversations for a user"""
    return [conv for conv in conversations.values() if conv['user_id'] == user_id]

def get_conversation_messages(conversation_id):
    """Get all messages for a conversation"""
    return messages.get(conversation_id, [])

def add_message(conversation_id, role, content):
    """Add a new message to a conversation"""
    import uuid
    message = {
        'id': str(uuid.uuid4()),
        'conversation_id': conversation_id,
        'role': role,
        'content': content,
        'created_at': datetime.now().isoformat()
    }
    
    if conversation_id not in messages:
        messages[conversation_id] = []
    
    messages[conversation_id].append(message)
    return message

def create_conversation(user_id, title="New Chat"):
    """Create a new conversation"""
    import uuid
    conversation_id = str(uuid.uuid4())
    conversation = {
        'id': conversation_id,
        'user_id': user_id,
        'title': title,
        'created_at': datetime.now().isoformat()
    }
    conversations[conversation_id] = conversation
    messages[conversation_id] = []
    return conversation

