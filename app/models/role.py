"""
Role Model
Represents user roles in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class Role(db.Model):
    """Role model for defining user permissions"""
    
    __tablename__ = 'roles'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Role details
    name = db.Column(db.String(50), unique=True, nullable=False, index=True)
    description = db.Column(db.String(255), nullable=True)
    
    # Permissions
    permissions = db.Column(db.Text, nullable=True)  # JSON string of permissions
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    users = db.relationship('User', back_populates='role', cascade='all, delete-orphan')
    
    def __init__(self, name, description=None, permissions=None):
        self.name = name
        self.description = description
        self.permissions = permissions
    
    def to_dict(self):
        """Convert role object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'permissions': self.permissions,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Role {self.name}>'