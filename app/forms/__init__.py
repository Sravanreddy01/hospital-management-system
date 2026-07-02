"""
app/forms/__init__.py - Forms Package Initialization
"""

from app.forms.auth_forms import LoginForm, RegistrationForm, ForgotPasswordForm, ResetPasswordForm
from app.forms.patient_forms import PatientProfileForm, FeedbackForm
from app.forms.doctor_forms import DoctorProfileForm, DoctorScheduleForm
from app.forms.appointment_forms import BookAppointmentForm, RescheduleAppointmentForm, CancelAppointmentForm
from app.forms.admin_forms import (
    AddDoctorForm, DepartmentForm, RoomForm, MedicineForm, SystemSettingsForm
)

__all__ = [
    # Auth
    'LoginForm', 'RegistrationForm', 'ForgotPasswordForm', 'ResetPasswordForm',
    # Patient
    'PatientProfileForm', 'FeedbackForm',
    # Doctor
    'DoctorProfileForm', 'DoctorScheduleForm',
    # Appointment
    'BookAppointmentForm', 'RescheduleAppointmentForm', 'CancelAppointmentForm',
    # Admin
    'AddDoctorForm', 'DepartmentForm', 'RoomForm', 'MedicineForm', 'SystemSettingsForm',
]
