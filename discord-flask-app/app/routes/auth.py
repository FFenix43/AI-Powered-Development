from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    # Here you would add logic to verify the username and password
    return jsonify({"message": "Login successful", "username": username}), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    # Here you would add logic to create a new user
    return jsonify({"message": "Registration successful", "username": username}), 201