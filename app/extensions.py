"""
app/extensions.py - Flask Extensions Initialization

This module initializes all Flask extensions used throughout the application.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_mail import Mail
from flask_wtf.csrf import CSRFProtect

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()
mail = Mail()
csrf = CSRFProtect()

__all__ = ['db', 'login_manager', 'migrate', 'mail', 'csrf']