from flask import Blueprint, request, jsonify

channels_bp = Blueprint('channels', __name__)

# In-memory storage for channels (for demonstration purposes)
channels = []

@channels_bp.route('/channels', methods=['GET'])
def list_channels():
    return jsonify(channels)

@channels_bp.route('/channels', methods=['POST'])
def create_channel():
    data = request.get_json()
    channel_name = data.get('name')
    if channel_name:
        new_channel = {'id': len(channels) + 1, 'name': channel_name}
        channels.append(new_channel)
        return jsonify(new_channel), 201
    return jsonify({'error': 'Channel name is required'}), 400

@channels_bp.route('/channels/<int:channel_id>', methods=['DELETE'])
def delete_channel(channel_id):
    global channels
    channels = [channel for channel in channels if channel['id'] != channel_id]
    return jsonify({'message': 'Channel deleted'}), 204