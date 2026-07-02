"""
Activity Log Model
Represents system activity logs in the hospital management system.
"""

from app.extensions import db
from datetime import datetime


class ActivityLog(db.Model):
    """Activity log model for tracking system activities"""
    
    __tablename__ = 'activity_logs'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Activity details
    action = db.Column(db.String(100), nullable=False)  # created, updated, deleted, viewed, etc.
    entity_type = db.Column(db.String(50), nullable=False)  # patient, doctor, appointment, etc.
    entity_id = db.Column(db.Integer, nullable=True)  # ID of the affected entity
    description = db.Column(db.Text, nullable=True)
    ip_address = db.Column(db.String(45), nullable=True)  # Supports IPv6
    user_agent = db.Column(db.Text, nullable=True)
    
    # Timestamp
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Foreign keys
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Relationships
    user = db.relationship('User', back_populates='activity_logs')
    
    def __init__(self, action, entity_type, user_id, entity_id=None, description=None, 
                 ip_address=None, user_agent=None):
        self.action = action
        self.entity_type = entity_type
        self.user_id = user_id
        self.entity_id = entity_id
        self.description = description
        self.ip_address = ip_address
        self.user_agent = user_agent
    
    def to_dict(self):
        """Convert activity log object to dictionary"""
        return {
            'id': self.id,
            'action': self.action,
            'entity_type': self.entity_type,
            'entity_id': self.entity_id,
            'description': self.description,
            'ip_address': self.ip_address,
            'user_agent': self.user_agent,
            'timestamp': self.timestamp.isoformat(),
            'user_id': self.user_id
        }
    
    def __repr__(self):
        return f'<ActivityLog {self.action} {self.entity_type}>'