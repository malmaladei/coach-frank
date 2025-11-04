"""
Database connection and models for Coach Frank
Uses PostgreSQL with psycopg2
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager
from datetime import datetime
import uuid
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv('DATABASE_URL')

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")


@contextmanager
def get_db_connection():
    """
    Context manager for database connections
    Automatically commits on success, rolls back on error, and closes connection
    """
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


@contextmanager
def get_db_cursor(commit=True):
    """
    Context manager for database cursor with RealDictCursor
    Returns results as dictionaries instead of tuples
    """
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        yield cursor
        if commit:
            conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()


# ==================== USER FUNCTIONS ====================

def get_user_by_id(user_id):
    """Get user by ID"""
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            "SELECT * FROM users WHERE id = %s",
            (user_id,)
        )
        return cursor.fetchone()


def get_user_by_email(email):
    """Get user by email"""
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )
        return cursor.fetchone()


def create_user(email, password_hash, name):
    """Create a new user"""
    user_id = str(uuid.uuid4())
    with get_db_cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO users (id, email, password_hash, name)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (user_id, email, password_hash, name)
        )
        return cursor.fetchone()


# ==================== CONVERSATION FUNCTIONS ====================

def get_user_conversations(user_id):
    """Get all conversations for a user, ordered by most recent"""
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            """
            SELECT * FROM conversations 
            WHERE user_id = %s 
            ORDER BY created_at DESC
            """,
            (user_id,)
        )
        conversations = cursor.fetchall()
        # Convert datetime objects to ISO strings
        for conv in conversations:
            if isinstance(conv['created_at'], datetime):
                conv['created_at'] = conv['created_at'].isoformat()
        return conversations


def get_conversation_by_id(conversation_id):
    """Get a conversation by ID"""
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            "SELECT * FROM conversations WHERE id = %s",
            (conversation_id,)
        )
        conv = cursor.fetchone()
        if conv and isinstance(conv['created_at'], datetime):
            conv['created_at'] = conv['created_at'].isoformat()
        return conv


def create_conversation(user_id, title="New Chat"):
    """Create a new conversation"""
    conversation_id = str(uuid.uuid4())
    with get_db_cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO conversations (id, user_id, title)
            VALUES (%s, %s, %s)
            RETURNING *
            """,
            (conversation_id, user_id, title)
        )
        conv = cursor.fetchone()
        if conv and isinstance(conv['created_at'], datetime):
            conv['created_at'] = conv['created_at'].isoformat()
        return conv


def delete_conversation(conversation_id):
    """Delete a conversation (CASCADE will delete associated messages)"""
    with get_db_cursor() as cursor:
        cursor.execute(
            "DELETE FROM conversations WHERE id = %s",
            (conversation_id,)
        )
        return cursor.rowcount > 0


# ==================== MESSAGE FUNCTIONS ====================

def get_conversation_messages(conversation_id):
    """Get all messages for a conversation, ordered chronologically"""
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            """
            SELECT * FROM messages 
            WHERE conversation_id = %s 
            ORDER BY created_at ASC
            """,
            (conversation_id,)
        )
        # Convert to list of dicts and format created_at as ISO string
        messages = cursor.fetchall()
        for msg in messages:
            if isinstance(msg['created_at'], datetime):
                msg['created_at'] = msg['created_at'].isoformat()
        return messages


def add_message(conversation_id, role, content):
    """Add a new message to a conversation"""
    message_id = str(uuid.uuid4())
    with get_db_cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO messages (id, conversation_id, role, content)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (message_id, conversation_id, role, content)
        )
        message = cursor.fetchone()
        # Convert created_at to ISO string
        if isinstance(message['created_at'], datetime):
            message['created_at'] = message['created_at'].isoformat()
        return message


def delete_conversation_messages(conversation_id):
    """Delete all messages for a conversation"""
    with get_db_cursor() as cursor:
        cursor.execute(
            "DELETE FROM messages WHERE conversation_id = %s",
            (conversation_id,)
        )
        return cursor.rowcount


# ==================== UTILITY FUNCTIONS ====================

def test_connection():
    """Test database connection"""
    try:
        with get_db_cursor(commit=False) as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            return result is not None
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False


def initialize_database():
    """
    Initialize database schema
    This is automatically done by Docker on first run via init_db.sql,
    but this function can be used for manual initialization
    """
    with open('init_db.sql', 'r') as f:
        sql = f.read()
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql)
        cursor.close()
    
    print("Database initialized successfully!")


if __name__ == '__main__':
    # Test connection
    if test_connection():
        print("✅ Database connection successful!")
    else:
        print("❌ Database connection failed!")

