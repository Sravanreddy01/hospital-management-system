"""
app/services/__init__.py - Services Package Initialization
"""

from app.services.auth_service import AuthService
from app.services.patient_service import PatientService
from app.services.doctor_service import DoctorService
from app.services.appointment_service import AppointmentService
from app.services.medical_record_service import MedicalRecordService
from app.services.billing_service import BillingService
from app.services.lab_service import LabService
from app.services.pharmacy_service import PharmacyService
from app.services.email_service import EmailService
from app.services.notification_service import NotificationService

__all__ = [
    'AuthService',
    'PatientService',
    'DoctorService',
    'AppointmentService',
    'MedicalRecordService',
    'BillingService',
    'LabService',
    'PharmacyService',
    'EmailService',
    'NotificationService',
]
