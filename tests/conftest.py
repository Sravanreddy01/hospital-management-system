"""
tests/conftest.py - Pytest Configuration

Provides fixtures and configuration for pytest tests.
"""

import pytest
from app import create_app, db
from app.models import User, Patient, Doctor, Department, Role
from datetime import datetime, date


@pytest.fixture
def app():
    """Create and configure a test application instance."""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create a test client for the application."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test CLI runner for the application."""
    return app.test_cli_runner()


@pytest.fixture
def init_database(app):
    """Initialize database with test data."""
    with app.app_context():
        # Create test department
        department = Department(
            name='Cardiology',
            description='Heart and cardiovascular care'
        )
        db.session.add(department)
        
        # Create test role
        role = Role(
            name='patient',
            description='Patient role'
        )
        db.session.add(role)
        
        # Create test user
        user = User(
            username='testuser',
            email='test@example.com',
            role='patient'
        )
        user.set_password('TestPassword123!')
        db.session.add(user)
        
        # Create test patient
        patient = Patient(
            user_id=user.id,
            first_name='John',
            last_name='Doe',
            date_of_birth=date(1990, 1, 1),
            gender='Male',
            phone='1234567890',
            blood_group='O+'
        )
        db.session.add(patient)
        
        # Create test doctor user
        doctor_user = User(
            username='testdoctor',
            email='doctor@example.com',
            role='doctor'
        )
        doctor_user.set_password('DoctorPassword123!')
        db.session.add(doctor_user)
        
        # Create test doctor
        doctor = Doctor(
            user_id=doctor_user.id,
            first_name='Jane',
            last_name='Smith',
            specialization='Cardiology',
            license_number='DOC12345',
            department_id=department.id,
            experience=10
        )
        db.session.add(doctor)
        
        db.session.commit()
        
        yield {
            'user': user,
            'patient': patient,
            'doctor_user': doctor_user,
            'doctor': doctor,
            'department': department
        }


@pytest.fixture
def auth_headers(client, init_database):
    """Create authentication headers for test requests."""
    response = client.post('/auth/login', json={
        'username': 'testuser',
        'password': 'TestPassword123!'
    })
    token = response.json.get('token')
    
    return {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }


@pytest.fixture
def doctor_auth_headers(client, init_database):
    """Create authentication headers for doctor test requests."""
    response = client.post('/auth/login', json={
        'username': 'testdoctor',
        'password': 'DoctorPassword123!'
    })
    token = response.json.get('token')
    
    return {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
