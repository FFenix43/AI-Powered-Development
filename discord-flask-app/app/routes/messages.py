from flask import Blueprint, request, jsonify

messages_bp = Blueprint('messages', __name__)

@messages_bp.route('/messages', methods=['GET'])
def get_messages():
    # Logic to retrieve messages from the database
    return jsonify({"messages": []})

@messages_bp.route('/messages', methods=['POST'])
def send_message():
    data = request.json
    # Logic to save the message to the database
    return jsonify({"message": "Message sent!"}), 201