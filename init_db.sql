-- Initialize Coach Frank Database Schema

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id VARCHAR(255) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Conversations table
CREATE TABLE IF NOT EXISTS conversations (
    id VARCHAR(255) PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(500) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Messages table
CREATE TABLE IF NOT EXISTS messages (
    id VARCHAR(255) PRIMARY KEY,
    conversation_id VARCHAR(255) NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    role VARCHAR(50) NOT NULL CHECK (role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_conversations_user_id ON conversations(user_id);
CREATE INDEX IF NOT EXISTS idx_conversations_created_at ON conversations(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX IF NOT EXISTS idx_messages_created_at ON messages(created_at);

-- Insert demo user (password is "password123")
INSERT INTO users (id, email, password_hash, name) 
VALUES (
    'user123',
    'demo@example.com',
    'scrypt:32768:8:1$BQS2SnVtqDGrrdeQ$6680fb8832d422dd2a93b60c6806524785ac5508748b39059689439459f58923eeadcb07557cfd37c2061d770e2440d77ba34636fc6336fd1eda377119217c8d',
    'Demo User'
) ON CONFLICT (id) DO NOTHING;

-- Insert demo conversations
INSERT INTO conversations (id, user_id, title, created_at) 
VALUES 
    ('conv1', 'user123', 'Kickflip Tips', '2025-11-01 10:00:00+00'),
    ('conv2', 'user123', 'Ollie Technique', '2025-11-01 09:00:00+00')
ON CONFLICT (id) DO NOTHING;

-- Insert demo messages for conv1
INSERT INTO messages (id, conversation_id, role, content, created_at)
VALUES
    ('msg1', 'conv1', 'user', 'How do I land a kickflip consistently?', '2025-11-01 10:00:00+00'),
    ('msg2', 'conv1', 'assistant', 'Hey! Landing kickflips consistently is all about muscle memory and body positioning. Here''s what you need to focus on:

1. **Foot Placement**: Your front foot should be at a 45-degree angle, just below the bolts. Back foot on the tail, toes hanging off slightly.

2. **The Pop**: Pop hard with your back foot. Don''t hold back.

3. **The Flick**: Slide your front foot up and OUT towards the nose corner. That diagonal flick is what spins the board.

4. **Stay Centered**: Keep your shoulders aligned with the board. Most people rotate their shoulders and that throws them off.

5. **Commit**: Watch the board complete the rotation, then stomp down with both feet over the bolts.

Practice the flick motion while just standing on the ground first. Get that muscle memory down. Then take it to the board rolling slow. You got this!', '2025-11-01 10:00:05+00'),
    ('msg3', 'conv1', 'user', 'My board keeps flying away from me. What am I doing wrong?', '2025-11-01 10:02:00+00'),
    ('msg4', 'conv1', 'assistant', 'Classic problem! If the board''s flying away, you''re probably doing one of these:

1. **Leaning Back**: You''re subconsciously leaning backwards when you pop. Keep your weight centered over the board.

2. **Flicking Too Hard**: You might be kicking the board away instead of flicking it. The flick should be more of a slide and snap, not a kick.

3. **Not Jumping Forward**: When the board''s moving, you need to jump slightly forward to stay with it. Practice rolling slow and focus on jumping WITH the board, not just straight up.

Try this: Do it stationary first. Get 10 good kickflips in a row standing still. Then do it rolling at walking speed. Gradually increase speed as you get more comfortable. Don''t rush it!', '2025-11-01 10:02:08+00')
ON CONFLICT (id) DO NOTHING;

-- Insert demo messages for conv2
INSERT INTO messages (id, conversation_id, role, content, created_at)
VALUES
    ('msg5', 'conv2', 'user', 'I want to learn to ollie higher. Any tips?', '2025-11-01 09:00:00+00'),
    ('msg6', 'conv2', 'assistant', 'Want to boost that ollie height? Let''s break it down:

1. **Snap Harder**: The height starts with the pop. Snap that tail down HARD and fast. Use your ankle, not just your whole leg.

2. **Suck Your Knees Up**: This is the secret! After you pop and slide, really bring your knees up to your chest. The board follows your feet.

3. **Slide Timing**: Slide your front foot forward and UP right after the pop. Don''t wait. The faster you slide, the higher you go.

4. **Level It Out**: At the peak, push your front foot forward to level the board. This maximizes your height.

5. **Jump Higher**: Sounds obvious, but jump like you''re trying to touch the ceiling. The board can only go as high as your feet go.

Practice ollies over progressively higher objects. Start with a stick, then a skateboard lying down, then a curb. Challenge yourself!', '2025-11-01 09:00:07+00')
ON CONFLICT (id) DO NOTHING;

