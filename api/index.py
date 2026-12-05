import sys
import os

# Add the backend folder to the path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend'))

from backend.main import app

# Vercel expects the variable to be named 'app' or 'handler'
app = app
