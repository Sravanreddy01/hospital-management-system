"""
run.py - Application Entry Point

This file runs the Flask development server.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import create_app, db
from app.models import (
    User, Patient, Doctor, Department, Appointment,
    MedicalRecord, Prescription, Medicine, LabTest, LabReport,
    Bill, Payment, Room, Bed, Role, Notification, Feedback, ActivityLog,
    Admission, Insurance, InsuranceClaim, LabRequest, Staff
)

# Create Flask app instance
app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Make objects available in Flask shell"""
    return {
        'db': db,
        'User': User,
        'Patient': Patient,
        'Doctor': Doctor,
        'Department': Department,
        'Appointment': Appointment,
        'MedicalRecord': MedicalRecord,
        'Prescription': Prescription,
        'Medicine': Medicine,
        'LabTest': LabTest,
        'LabReport': LabReport,
        'LabRequest': LabRequest,
        'Bill': Bill,
        'Payment': Payment,
        'Room': Room,
        'Bed': Bed,
        'Admission': Admission,
        'Role': Role,
        'Notification': Notification,
        'Feedback': Feedback,
        'ActivityLog': ActivityLog,
        'Insurance': Insurance,
        'InsuranceClaim': InsuranceClaim,
        'Staff': Staff
    }

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', False)
    )