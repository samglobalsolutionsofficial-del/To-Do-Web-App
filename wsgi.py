import os
import sys

# Add the project directory to the Python path
project_home = '/home/yourusername/todo_app'  # Change this to your actual path on PythonAnywhere
if project_home not in sys.path:
    sys.path.append(project_home)

from app import create_app

# Create the Flask application
app = create_app()

# For PythonAnywhere, the app is exposed as 'application'
application = app
