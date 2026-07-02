"""
Models Package Initialization
Import all models to ensure they are registered with SQLAlchemy.
"""

from .user import User
from .role import Role
from .patient import Patient
from .doctor import Doctor
from .department import Department
from .appointment import Appointment
from .medical_record import MedicalRecord
from .prescription import Prescription
from .medicine import Medicine
from .lab_test import LabTest
from .lab_report import LabReport
from .lab_request import LabRequest
from .billing import Bill
from .payment import Payment
from .room import Room
from .bed import Bed
from .admission import Admission
from .notification import Notification
from .feedback import Feedback
from .activity_log import ActivityLog
from .insurance import Insurance
from .insurance_claim import InsuranceClaim
from .staff import Staff

# List of all models for easy access
all_models = [
    User,
    Role,
    Patient,
    Doctor,
    Department,
    Appointment,
    MedicalRecord,
    Prescription,
    Medicine,
    LabTest,
    LabReport,
    LabRequest,
    Bill,
    Payment,
    Room,
    Bed,
    Admission,
    Notification,
    Feedback,
    ActivityLog,
    Insurance,
    InsuranceClaim,
    Staff
]