from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object('app.config.Config')

    # Register blueprints
    from app.routes import auth, channels, messages
    app.register_blueprint(auth.bp)
    app.register_blueprint(channels.bp)
    app.register_blueprint(messages.bp)

    return app