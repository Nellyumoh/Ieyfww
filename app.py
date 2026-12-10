import sys
import os

# Ensure the root and backend folders are in the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

# Import the FastAPI app
from backend.main import app
