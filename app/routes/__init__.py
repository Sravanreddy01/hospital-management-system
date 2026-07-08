"""
app/routes/__init__.py - Routes Package Initialization

Exports all blueprint instances for registration in the app factory.
"""

from app.routes.public import public_bp
from app.routes.auth import auth_bp
from app.routes.patient import patient_bp
from app.routes.doctor import doctor_bp
from app.routes.admin import admin_bp
from app.routes.staff import staff_bp
from app.routes.appointment import appointment_bp
from app.routes.medical_record import medical_record_bp
from app.routes.billing import billing_bp
from app.routes.lab import lab_bp
from app.routes.pharmacy import pharmacy_bp
from app.routes.reports import reports_bp

__all__ = [
    'public_bp',
    'auth_bp',
    'patient_bp',
    'doctor_bp',
    'admin_bp',
    'staff_bp',
    'appointment_bp',
    'medical_record_bp',
    'billing_bp',
    'lab_bp',
    'pharmacy_bp',
    'reports_bp',
]
