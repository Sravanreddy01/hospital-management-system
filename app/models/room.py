"""
Room Model
Represents a room in the hospital.
"""

from app.extensions import db
from datetime import datetime


class Room(db.Model):
    """Room model for hospital rooms"""
    
    __tablename__ = 'rooms'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Room details
    room_number = db.Column(db.String(20), unique=True, nullable=False, index=True)
    room_type = db.Column(db.String(50), nullable=False)  # general, private, icu, operation_theater, etc.
    floor = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=True)
    daily_rate = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    status = db.Column(db.String(20), default='available', nullable=False)  # available, occupied, maintenance, reserved
    
    # Capacity
    capacity = db.Column(db.Integer, default=1, nullable=False)
    current_occupancy = db.Column(db.Integer, default=0, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    beds = db.relationship('Bed', back_populates='room', cascade='all, delete-orphan')
    admissions = db.relationship('Admission', back_populates='room', cascade='all, delete-orphan')
    
    def __init__(self, room_number, room_type, floor, daily_rate, description=None, 
                 capacity=1, current_occupancy=0):
        self.room_number = room_number
        self.room_type = room_type
        self.floor = floor
        self.daily_rate = daily_rate
        self.description = description
        self.capacity = capacity
        self.current_occupancy = current_occupancy
    
    def to_dict(self):
        """Convert room object to dictionary"""
        return {
            'id': self.id,
            'room_number': self.room_number,
            'room_type': self.room_type,
            'floor': self.floor,
            'description': self.description,
            'daily_rate': float(self.daily_rate),
            'is_active': self.is_active,
            'status': self.status,
            'capacity': self.capacity,
            'current_occupancy': self.current_occupancy,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_available(self):
        """Check if room is available"""
        return self.status == 'available' and self.current_occupancy < self.capacity
    
    def get_available_beds(self):
        """Get number of available beds in the room"""
        return self.capacity - self.current_occupancy
    
    def __repr__(self):
        return f'<Room {self.room_number}>'