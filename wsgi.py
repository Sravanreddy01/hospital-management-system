"""
WSGI config for Hospital Management System.

This module exposes a module-level ``application`` object for production WSGI
servers such as Gunicorn or uWSGI.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set default environment
os.environ.setdefault('FLASK_ENV', 'production')

# Import the Flask application
from app import create_app

# Create the WSGI application
application = create_app(os.getenv('FLASK_ENV', 'production'))


if __name__ == "__main__":
    application.run()