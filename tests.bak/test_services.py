"""
tests/test_services.py - Service Layer Tests

Tests for business logic in service modules.
"""

import pytest
from app.services.patient_service import PatientService
from app.services.doctor_service import DoctorService
from app.services.appointment_service import AppointmentService
from app.services.billing_service import BillingService
from datetime import date


class TestPatientService:
    """Test Patient Service."""
    
    def test_get_patient_by_user_id(self, app, init_database):
        """Test getting patient by user ID."""
        with app.app_context():
            data = init_database
            service = PatientService()
            patient = service.get_patient_by_user_id(data['user'].id)
            
            assert patient is not None
            assert patient.first_name == 'John'
    
    def test_update_patient_profile(self, app, init_database):
        """Test updating patient profile."""
        with app.app_context():
            data = init_database
            service = PatientService()
            
            updated_patient = service.update_patient_profile(
                data['user'].id,
                {'phone': '9876543210', 'address': 'New Address'}
            )
            
            assert updated_patient.phone == '9876543210'
            assert updated_patient.address == 'New Address'


class TestDoctorService:
    """Test Doctor Service."""
    
    def test_get_doctor_by_user_id(self, app, init_database):
        """Test getting doctor by user ID."""
        with app.app_context():
            data = init_database
            service = DoctorService()
            doctor = service.get_doctor_by_user_id(data['doctor_user'].id)
            
            assert doctor is not None
            assert doctor.first_name == 'Jane'
    
    def test_get_today_appointments(self, app, init_database):
        """Test getting today's appointments for doctor."""
        with app.app_context():
            data = init_database
            service = DoctorService()
            appointments = service.get_today_appointments(data['doctor_user'].id)
            
            assert appointments is not None
            assert isinstance(appointments, list)


class TestAppointmentService:
    """Test Appointment Service."""
    
    def test_get_available_slots(self, app, init_database):
        """Test getting available appointment slots."""
        with app.app_context():
            data = init_database
            service = AppointmentService()
            slots = service.get_available_slots(data['doctor'].id, date(2024, 1, 15))
            
            assert slots is not None
            assert isinstance(slots, list)
    
    def test_book_appointment(self, app, init_database):
        """Test booking an appointment."""
        with app.app_context():
            data = init_database
            service = AppointmentService()
            
            appointment = service.book_appointment(
                data['user'].id,
                {
                    'doctor_id': data['doctor'].id,
                    'department_id': data['department'].id,
                    'date': '2024-01-15',
                    'time': '10:00',
                    'reason': 'Regular checkup'
                }
            )
            
            assert appointment is not None
            assert appointment.status == 'Scheduled'


class TestBillingService:
    """Test Billing Service."""
    
    def test_create_bill(self, app, init_database):
        """Test creating a bill."""
        with app.app_context():
            data = init_database
            service = BillingService()
            
            bill = service.create_bill({
                'patient_id': data['patient'].id,
                'total_amount': 100.00,
                'description': 'Consultation fee'
            })
            
            assert bill is not None
            assert bill.total_amount == 100.00
    
    def test_get_total_revenue(self, app):
        """Test getting total revenue."""
        with app.app_context():
            service = BillingService()
            revenue = service.get_total_revenue()
            
            assert revenue >= 0


class TestServiceErrorHandling:
    """Test service error handling."""
    
    def test_invalid_patient_id(self, app):
        """Test handling invalid patient ID."""
        with app.app_context():
            service = PatientService()
            patient = service.get_patient_by_user_id(99999)
            
            assert patient is None
    
    def test_invalid_doctor_id(self, app):
        """Test handling invalid doctor ID."""
        with app.app_context():
            service = DoctorService()
            doctor = service.get_doctor_by_user_id(99999)
            
            assert doctor is None
