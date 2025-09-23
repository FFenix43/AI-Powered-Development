// This file contains the JavaScript code for client-side functionality. 

document.addEventListener('DOMContentLoaded', function() {
    console.log("Discord-like Flask app is running!");

    // Example function to handle sending messages
    const sendMessage = () => {
        const messageInput = document.getElementById('message-input');
        const message = messageInput.value;

        if (message) {
            // Here you would typically send the message to the server
            console.log("Sending message:", message);
            messageInput.value = ''; // Clear the input after sending
        }
    };

    // Event listener for the send button
    const sendButton = document.getElementById('send-button');
    if (sendButton) {
        sendButton.addEventListener('click', sendMessage);
    }
});