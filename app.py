# app.py
# In the requirement file add "pip install Flask"
# "python app.py" - running the application
from flask import Flask

# Create an app instance
app = Flask(__name__)

# Define a route for the home page ("/")
@app.route("/")
def hello_world():
    """Returns a simple greeting message."""
    return "Hello, World!"

# This block allows you to run the application directly using 'python app.py'
if __name__ == "__main__":
    # Run the Flask app in debug mode
    app.run(debug=True)