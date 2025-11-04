/**
 * Coach Frank - Chat Functionality
 * Handles dynamic chat updates via AJAX
 */

// Wait for DOM to be ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('Chat.js loaded - DOM ready');
    
    // Get DOM elements
    const messageForm = document.getElementById('message-form');
    const messageInput = document.getElementById('message-input');
    const messagesContainer = document.getElementById('messages-container');
    const sendBtn = document.getElementById('send-btn');
    const loadingIndicator = document.getElementById('loading-indicator');
    const newChatBtn = document.getElementById('new-chat-btn');
    
    console.log('Form element:', messageForm);
    console.log('Conversation ID:', typeof CONVERSATION_ID !== 'undefined' ? CONVERSATION_ID : 'not defined');

    /**
     * Append a message to the chat UI
     */
    function appendMessage(message) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`;
        
        const bubbleDiv = document.createElement('div');
        bubbleDiv.className = `max-w-3xl ${message.role === 'user' ? 'bg-purple-600' : 'bg-gray-700'} rounded-lg px-6 py-4`;
        
        // Add Coach Frank header for assistant messages
        if (message.role === 'assistant') {
            const headerDiv = document.createElement('div');
            headerDiv.className = 'flex items-center gap-2 mb-2';
            headerDiv.innerHTML = `
                <span class="text-xl">🛹</span>
                <span class="font-semibold text-purple-300">Coach Frank</span>
            `;
            bubbleDiv.appendChild(headerDiv);
        }
        
        // Add message content
        const contentDiv = document.createElement('div');
        contentDiv.className = 'text-white whitespace-pre-wrap';
        contentDiv.textContent = message.content;
        bubbleDiv.appendChild(contentDiv);
        
        // Add timestamp
        const timeDiv = document.createElement('div');
        timeDiv.className = `text-xs ${message.role === 'user' ? 'text-purple-200' : 'text-gray-400'} mt-2`;
        const time = new Date(message.created_at).toLocaleTimeString('en-US', { 
            hour: '2-digit', 
            minute: '2-digit' 
        });
        timeDiv.textContent = time;
        bubbleDiv.appendChild(timeDiv);
        
        messageDiv.appendChild(bubbleDiv);
        
        // Insert before loading indicator
        messagesContainer.insertBefore(messageDiv, loadingIndicator);
        
        // Scroll to bottom
        scrollToBottom();
    }

    /**
     * Scroll chat to bottom
     */
    function scrollToBottom() {
        if (messagesContainer) {
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
    }

    /**
     * Show loading indicator
     */
    function showLoading() {
        if (loadingIndicator) {
            loadingIndicator.classList.remove('hidden');
            scrollToBottom();
        }
    }

    /**
     * Hide loading indicator
     */
    function hideLoading() {
        if (loadingIndicator) {
            loadingIndicator.classList.add('hidden');
        }
    }

    /**
     * Disable/enable form inputs
     */
    function setFormDisabled(disabled) {
        if (messageInput) messageInput.disabled = disabled;
        if (sendBtn) {
            sendBtn.disabled = disabled;
            sendBtn.textContent = disabled ? 'Sending...' : 'Send';
        }
    }

    /**
     * Send message to backend
     */
    async function sendMessage(content) {
        if (typeof CONVERSATION_ID === 'undefined' || !CONVERSATION_ID) {
            alert('No conversation selected. Please select or create a conversation.');
            return;
        }
        
        try {
            console.log('Sending message:', content);
            setFormDisabled(true);
            showLoading();
            
            const response = await fetch(`/api/conversations/${CONVERSATION_ID}/messages`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ content })
            });
            
            if (!response.ok) {
                throw new Error('Failed to send message');
            }
            
            const data = await response.json();
            console.log('Response:', data);
            
            // Append user message
            appendMessage(data.user_message);
            
            // Append assistant message
            appendMessage(data.assistant_message);
            
        } catch (error) {
            console.error('Error sending message:', error);
            alert('Failed to send message. Please try again.');
        } finally {
            hideLoading();
            setFormDisabled(false);
            if (messageInput) messageInput.focus();
        }
    }

    /**
     * Create a new conversation
     */
    async function createNewConversation() {
        try {
            const response = await fetch('/api/conversations', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ title: 'New Chat' })
            });
            
            if (!response.ok) {
                throw new Error('Failed to create conversation');
            }
            
            const conversation = await response.json();
            
            // Redirect to new conversation
            window.location.href = `/dashboard/${conversation.id}`;
            
        } catch (error) {
            console.error('Error creating conversation:', error);
            alert('Failed to create new conversation. Please try again.');
        }
    }

    /**
     * Handle form submission
     */
    if (messageForm) {
        messageForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            console.log('Form submitted via submit button');
            
            const content = messageInput.value.trim();
            
            if (!content) {
                return;
            }
            
            // Clear input
            messageInput.value = '';
            
            // Send message
            await sendMessage(content);
        });
    }

    /**
     * Handle Enter key in message input (submit on Enter, new line on Shift+Enter)
     */
    if (messageInput) {
        messageInput.addEventListener('keydown', async (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                console.log('Enter key pressed');
                
                const content = messageInput.value.trim();
                
                if (!content) {
                    return;
                }
                
                // Clear input
                messageInput.value = '';
                
                // Send message
                await sendMessage(content);
            }
        });
    }

    /**
     * Handle new chat button
     */
    if (newChatBtn) {
        newChatBtn.addEventListener('click', async () => {
            await createNewConversation();
        });
    }

    /**
     * Auto-focus message input on page load
     */
    if (messageInput) {
        messageInput.focus();
    }

    /**
     * Scroll to bottom on page load
     */
    scrollToBottom();
    
}); // End DOMContentLoaded
