from app.extensions import db
from datetime import datetime

class Staff(db.Model):
    """Staff model for hospital employees"""
    __tablename__ = 'staff'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(50), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    position = db.Column(db.String(100), nullable=False)  # Nurse, Receptionist, Technician, etc.
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    phone = db.Column(db.String(20))
    hire_date = db.Column(db.Date, nullable=False)
    salary = db.Column(db.Numeric(10, 2))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('staff', uselist=False, cascade='all, delete-orphan'))
    department = db.relationship('Department', backref='staff', lazy=True)
    
    def get_full_name(self):
        """Get staff's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def __repr__(self):
        return f'<Staff {self.employee_id}>'
