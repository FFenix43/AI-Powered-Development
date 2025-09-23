# Discord Flask App

This project is a basic implementation of a chat application similar to Discord, built using Flask. It includes user authentication, channel management, and message handling.

## Project Structure

```
discord-flask-app
├── app
│   ├── __init__.py
│   ├── extensions.py
│   ├── config.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── channels.py
│   │   └── messages.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── channel.py
│   │   └── message.py
│   ├── templates
│   │   ├── base.html
│   │   ├── index.html
│   │   └── channel.html
│   └── static
│       ├── css
│       │   └── style.css
│       └── js
│           └── main.js
├── run.py
├── requirements.txt
├── .flaskenv
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd discord-flask-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Set up environment variables in the `.flaskenv` file.
2. Run the application:
   ```
   python run.py
   ```
3. Open your browser and go to `http://127.0.0.1:5000` to access the application.

## Features

- User authentication (login and registration)
- Channel creation and management
- Sending and retrieving messages

## Contributing

Feel free to submit issues or pull requests for any improvements or features you would like to see!