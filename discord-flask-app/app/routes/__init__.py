from flask import Blueprint, render_template
# Create a blueprint for the routes
main = Blueprint('main', __name__)

@main.route("/")
def index():
    return render_template("index.html")

# Import routes to register them
from .auth import *
from .channels import *
from .messages import *