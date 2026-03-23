// static/script.js
document.addEventListener('DOMContentLoaded', function() {
    const chatMessages = document.getElementById('chat-messages');
    const userInput = document.getElementById('user-input');
    const sendButton = document.getElementById('send-btn');
    const typingIndicator = document.getElementById('typing-indicator');
    
    // Function to add a message to the chat
    function addMessage(message, isUser = false) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message');
        messageElement.classList.add(isUser ? 'user-message' : 'bot-message');
        messageElement.textContent = message;
        
        // Hide typing indicator before adding new message
        typingIndicator.style.display = 'none';
        
        // Add message to chat
        chatMessages.appendChild(messageElement);
        
        // Scroll to the bottom of the chat
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    // Function to show the typing indicator
    function showTypingIndicator() {
        typingIndicator.style.display = 'block';
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    // Function to process user input
    function processUserInput() {
        const message = userInput.value.trim();
        
        if (message === '') return;
        
        // Add user message to chat
        addMessage(message, true);
        
        // Clear input field
        userInput.value = '';
        
        // Show typing indicator
        showTypingIndicator();
        
        // Send request to server
        fetch('/get_response', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message }),
        })
        .then(response => response.json())
        .then(data => {
            // Add a small delay to simulate typing
            setTimeout(() => {
                addMessage(data.response);
            }, 1000);
        })
        .catch(error => {
            console.error('Error:', error);
            setTimeout(() => {
                addMessage('Sorry, I encountered an error processing your request.');
            }, 1000);
        });
    }
    
    // Event listeners
    sendButton.addEventListener('click', processUserInput);
    
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            processUserInput();
        }
    });
    
    // Add click event listeners to suggested topics
    document.querySelectorAll('.tips-list li').forEach(item => {
        item.addEventListener('click', function() {
            userInput.value = this.textContent;
            processUserInput();
        });
        // Add cursor pointer style
        item.style.cursor = 'pointer';
    });
    
    // Focus on input field when page loads
    userInput.focus();
});