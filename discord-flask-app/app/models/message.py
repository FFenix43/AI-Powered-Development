class Message:
    def __init__(self, content, sender_id, channel_id):
        self.content = content
        self.sender_id = sender_id
        self.channel_id = channel_id

    def __repr__(self):
        return f"<Message {self.content} from {self.sender_id} in channel {self.channel_id}>"