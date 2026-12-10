import os
import sys

# Vercel serverless entry point for the Flask app in src/main.py.
# The Vercel Python runtime serves files under api/ as serverless
# functions; a Flask app exported as `app` is served directly.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.main import app  # noqa: E402,F401
