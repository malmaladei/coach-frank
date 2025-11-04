"""
OpenAI integration for Coach Frank
Handles text generation and image analysis using GPT-5
"""
import os
import httpx
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI client (initialized lazily)
_client = None

def get_client():
    """Get or create OpenAI client"""
    global _client
    if _client is None:
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        
        # Create httpx client without proxy settings to avoid compatibility issues
        http_client = httpx.Client(
            timeout=60.0,
            follow_redirects=True
        )
        
        _client = OpenAI(
            api_key=api_key,
            http_client=http_client
        )
    return _client

# Coach Frank's personality and expertise
COACH_FRANK_SYSTEM_PROMPT = """You are Coach Frank, a legendary skateboarding coach from the underground skate scene. 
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
Use a casual, friendly tone. Don't be overly formal. Think of yourself as a cool older 
skater who's seen it all and wants to pass on knowledge."""


def generate_coach_response(conversation_history):
    """
    Generate a response from Coach Frank based on conversation history
    
    Args:
        conversation_history: List of message dicts with 'role' and 'content'
        
    Returns:
        str: Coach Frank's response
    """
    try:
        client = get_client()
        
        # Build messages for OpenAI API
        messages = [
            {"role": "system", "content": COACH_FRANK_SYSTEM_PROMPT}
        ]
        
        # Add conversation history
        for msg in conversation_history:
            messages.append({
                "role": msg['role'],
                "content": msg['content']
            })
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",  # Using latest GPT-4o model (best available as of Nov 2024)
            messages=messages,
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        # Return a fallback response if API fails
        return "Yo, I'm having some technical difficulties right now. Give me a sec and try again!"


def analyze_skateboarding_image(image_url, user_question=None):
    """
    Analyze a skateboarding photo using GPT-5 Vision
    
    Args:
        image_url: URL or path to the image
        user_question: Optional question from the user about the image
        
    Returns:
        str: Analysis from Coach Frank
    """
    try:
        client = get_client()
        
        prompt = user_question if user_question else "Analyze this skateboarding photo. What trick is being attempted? What's good and what needs improvement?"
        
        messages = [
            {"role": "system", "content": COACH_FRANK_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}}
                ]
            }
        ]
        
        response = client.chat.completions.create(
            model="gpt-4o",  # GPT-4o has built-in vision capabilities
            messages=messages,
            max_tokens=500
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return "Couldn't analyze that photo right now. Make sure the image is clear and try again!"

