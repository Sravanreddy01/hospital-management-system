"""
WSGI config for Hospital Management System.

This module contains the WSGI application used by Django's development server
and any production WSGI deployments. It should expose a module-level variable
named ``application``. Django's ``runserver`` and ``runfcgi`` commands discover
this application via the ``WSGI_APPLICATION`` setting.

Usually you will have the standard Django WSGI application here, but it also
might make sense to replace the whole Django WSGI application with a custom one
that later delegates to the Django one. For example, you could introduce WSGI
middleware here, or combine a Django application with an application of another
framework.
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