"""
tests/test_models.py - Database Model Tests

Tests for all database models including relationships,
validations, and methods.
"""

import pytest
from datetime import datetime, date
from app.models import (
    User, Patient, Doctor, Department, Appointment,
    MedicalRecord, Prescription, Medicine, LabTest, LabReport,
    LabTest, LabReport, Bill, Payment, Room, Bed, Admission, Insurance, InsuranceClaim,
    LabRequest, Notification, Feedback, ActivityLog, Staff
)


class TestUser:
    """Test User model."""
    
    def test_create_user(self, app):
        """Test creating a new user."""
        with app.app_context():
            user = User(
                username='testuser',
                email='test@example.com',
                role='patient'
            )
            user.set_password('TestPassword123!')
            
            assert user.username == 'testuser'
            assert user.email == 'test@example.com'
            assert user.role == 'patient'
            assert user.check_password('TestPassword123!')
            assert not user.check_password('WrongPassword')
    
    def test_password_hashing(self, app):
        """Test password hashing and verification."""
        with app.app_context():
            user = User(username='test', email='test@test.com', role='patient')
            user.set_password('password123')
            
            assert user.password_hash != 'password123'
            assert user.check_password('password123')
            assert not user.check_password('wrongpassword')
    
    def test_reset_token(self, app):
        """Test password reset token generation and verification."""
        with app.app_context():
            user = User(username='test', email='test@test.com', role='patient')
            user.set_password('password123')
            
            token = user.get_reset_password_token()
            assert token is not None
            
            verified_user = User.verify_reset_password_token(token)
            assert verified_user == user


class TestPatient:
    """Test Patient model."""
    
    def test_create_patient(self, app):
        """Test creating a new patient."""
        with app.app_context():
            user = User(username='test', email='test@test.com', role='patient')
            user.set_password('password123')
            
            patient = Patient(
                user_id=user.id,
                first_name='John',
                last_name='Doe',
                date_of_birth=date(1990, 1, 1),
                gender='Male',
                blood_group='O+'
            )
            
            assert patient.first_name == 'John'
            assert patient.last_name == 'Doe'
            assert patient.get_full_name() == 'John Doe'


class TestDoctor:
    """Test Doctor model."""
    
    def test_create_doctor(self, app):
        """Test creating a new doctor."""
        with app.app_context():
            user = User(username='doctor', email='doctor@test.com', role='doctor')
            user.set_password('password123')
            
            doctor = Doctor(
                user_id=user.id,
                first_name='Jane',
                last_name='Smith',
                specialization='Cardiology',
                license_number='DOC12345'
            )
            
            assert doctor.first_name == 'Jane'
            assert doctor.specialization == 'Cardiology'
            assert doctor.get_full_name() == 'Dr. Jane Smith'


class TestDepartment:
    """Test Department model."""
    
    def test_create_department(self, app):
        """Test creating a new department."""
        with app.app_context():
            department = Department(
                name='Cardiology',
                description='Heart care department'
            )
            
            assert department.name == 'Cardiology'
            assert department.description == 'Heart care department'


class TestAppointment:
    """Test Appointment model."""
    
    def test_create_appointment(self, app, init_database):
        """Test creating a new appointment."""
        with app.app_context():
            data = init_database
            appointment = Appointment(
                patient_id=data['patient'].id,
                doctor_id=data['doctor'].id,
                department_id=data['department'].id,
                date=date(2024, 1, 15),
                reason='Regular checkup',
                status='Scheduled'
            )
            
            assert appointment.patient_id == data['patient'].id
            assert appointment.doctor_id == data['doctor'].id
            assert appointment.status == 'Scheduled'
    
    def test_status_badge_class(self, app, init_database):
        """Test status badge class method."""
        with app.app_context():
            data = init_database
            appointment = Appointment(
                patient_id=data['patient'].id,
                doctor_id=data['doctor'].id,
                department_id=data['department'].id,
                date=date(2024, 1, 15),
                reason='Checkup',
                status='Confirmed'
            )
            
            assert appointment.get_status_badge_class() == 'badge-success'


class TestMedicine:
    """Test Medicine model."""
    
    def test_create_medicine(self, app):
        """Test creating a new medicine."""
        with app.app_context():
            medicine = Medicine(
                name='Aspirin',
                generic_name='Acetylsalicylic acid',
                dosage_form='Tablet',
                strength='500mg',
                unit_price=5.99,
                stock_quantity=100,
                reorder_level=20
            )
            
            assert medicine.name == 'Aspirin'
            assert not medicine.is_low_stock()
    
    def test_low_stock(self, app):
        """Test low stock detection."""
        with app.app_context():
            medicine = Medicine(
                name='Test Medicine',
                stock_quantity=10,
                reorder_level=20
            )
            
            assert medicine.is_low_stock()
    
    def test_expired_medicine(self, app):
        """Test expired medicine detection."""
        with app.app_context():
            from datetime import timedelta
            
            medicine = Medicine(
                name='Test Medicine',
                expiry_date=datetime.now().date() - timedelta(days=1)
            )
            
            assert medicine.is_expired()


class TestBilling:
    """Test Bill model."""
    
    def test_create_billing(self, app, init_database):
        """Test creating a new bill."""
        with app.app_context():
            data = init_database
            bill = Billing(
                patient_id=data['patient'].id,
                total_amount=100.00,
                paid_amount=50.00,
                status='Partial'
            )
            
            assert bill.total_amount == 100.00
            assert bill.get_balance() == 50.00
            assert not bill.is_paid()
    
    def test_paid_bill(self, app, init_database):
        """Test fully paid bill."""
        with app.app_context():
            data = init_database
            bill = Billing(
                patient_id=data['patient'].id,
                total_amount=100.00,
                paid_amount=100.00,
                status='Paid'
            )
            
            assert bill.is_paid()
            assert bill.get_balance() == 0


class TestRoom:
    """Test Room model."""
    
    def test_create_room(self, app):
        """Test creating a new room."""
        with app.app_context():
            room = Room(
                room_number='101',
                room_type='Private',
                floor=1,
                daily_rate=150.00,
                capacity=1,
                current_occupancy=0
            )
            
            assert room.room_number == '101'
            assert room.is_available()
    
    def test_room_occupancy(self, app):
        """Test room availability based on occupancy."""
        with app.app_context():
            room = Room(
                room_number='102',
                capacity=2,
                current_occupancy=2
            )
            
            assert not room.is_available()


class TestInsurance:
    """Test Insurance model."""
    
    def test_create_insurance(self, app, init_database):
        """Test creating insurance."""
        with app.app_context():
            data = init_database
            insurance = Insurance(
                patient_id=data['patient'].id,
                policy_number='POL12345',
                provider='Blue Cross',
                plan_name='Premium',
                effective_date=date(2024, 1, 1),
                expiration_date=date(2025, 1, 1),
                coverage_percentage=80
            )
            
            assert insurance.policy_number == 'POL12345'
            assert insurance.is_valid()
    
    def test_expired_insurance(self, app, init_database):
        """Test expired insurance."""
        with app.app_context():
            data = init_database
            from datetime import timedelta
            
            insurance = Insurance(
                patient_id=data['patient'].id,
                policy_number='POL12346',
                provider='Test Insurance',
                effective_date=date(2020, 1, 1),
                expiration_date=datetime.now().date() - timedelta(days=1)
            )
            
            assert not insurance.is_valid()


class TestNotification:
    """Test Notification model."""
    
    def test_create_notification(self, app, init_database):
        """Test creating a notification."""
        with app.app_context():
            data = init_database
            notification = Notification(
                user_id=data['user'].id,
                title='Appointment Reminder',
                message='Your appointment is tomorrow at 10:00 AM',
                notification_type='Appointment'
            )
            
            assert notification.title == 'Appointment Reminder'
            assert not notification.is_read
    
    def test_mark_as_read(self, app, init_database):
        """Test marking notification as read."""
        with app.app_context():
            data = init_database
            notification = Notification(
                user_id=data['user'].id,
                title='Test',
                message='Test message'
            )
            
            notification.mark_as_read()
            
            assert notification.is_read
            assert notification.read_at is not None


class TestActivityLog:
    """Test Activity Log model."""
    
    def test_create_activity_log(self, app, init_database):
        """Test creating an activity log."""
        with app.app_context():
            data = init_database
            log = ActivityLog(
                user_id=data['user'].id,
                action='LOGIN',
                entity_type='User',
                entity_id=data['user'].id,
                description='User logged in',
                ip_address='192.168.1.1'
            )
            
            assert log.action == 'LOGIN'
            assert log.entity_type == 'User'
