"""
User Model
Represents a user in the hospital management system.
This is the base model for all users (patients, doctors, staff, admins).
"""

from app.extensions import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin


class User(UserMixin, db.Model):
    """User model for all system users"""
    
    __tablename__ = 'users'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # User credentials
    username = db.Column(db.String(100), unique=True, nullable=False, index=True)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    
    # User details
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    profile_picture = db.Column(db.String(255), nullable=True)
    date_of_birth = db.Column(db.Date, nullable=True)
    gender = db.Column(db.String(10), nullable=True)
    address = db.Column(db.Text, nullable=True)
    
    # Account status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    is_verified = db.Column(db.Boolean, default=False, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Foreign keys
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    
    # Relationships
    role = db.relationship('Role', back_populates='users')
    notifications = db.relationship('Notification', back_populates='user', cascade='all, delete-orphan')
    activity_logs = db.relationship('ActivityLog', back_populates='user', cascade='all, delete-orphan')
    
    def __init__(self, username, email, password=None, first_name=None, last_name=None, role_id=None, role=None,
                 phone=None, profile_picture=None, date_of_birth=None, gender=None, address=None):
        self.username = username
        self.email = email.lower()
        self.set_password(password or 'ChangeMe123!')
        self.first_name = first_name or username
        self.last_name = last_name or 'User'
        if role_id is not None:
            self.role_id = role_id
        elif role is not None:
            from app.models import Role
            role_obj = next(
                (item for item in db.session.new if isinstance(item, Role) and item.name == role),
                None,
            )
            if role_obj is None:
                role_obj = Role(name=role)
            self.role = role_obj
        self.phone = phone
        self.profile_picture = profile_picture
        self.date_of_birth = date_of_birth
        self.gender = gender
        self.address = address
    
    def set_password(self, password):
        """Hash and set the user's password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if the provided password matches the hashed password"""
        return check_password_hash(self.password_hash, password)
    
    def get_full_name(self):
        """Return the user's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def is_admin(self):
        """Check if the user has admin role"""
        return self.role.name.lower() == 'admin'
    
    def is_doctor(self):
        """Check if the user has doctor role"""
        return self.role.name.lower() == 'doctor'
    
    def is_patient(self):
        """Check if the user has patient role"""
        return self.role.name.lower() == 'patient'
    
    def is_staff(self):
        """Check if the user has staff role"""
        return self.role.name.lower() == 'staff'
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'profile_picture': self.profile_picture,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'gender': self.gender,
            'address': self.address,
            'is_active': self.is_active,
            'is_verified': self.is_verified,
            'role_id': self.role_id,
            'role_name': self.role.name if self.role else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<User {self.username}>'
