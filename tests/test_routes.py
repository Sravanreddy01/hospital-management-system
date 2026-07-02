"""
tests/test_routes.py - Route Tests

Tests for all application routes including authentication,
patient, doctor, admin, and other modules.
"""

import pytest
import json
from flask import url_for


class TestPublicRoutes:
    """Test public routes."""
    
    def test_home_page(self, client):
        """Test home page loads."""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_about_page(self, client):
        """Test about page loads."""
        response = client.get('/about')
        assert response.status_code == 200
    
    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'service' in data


class TestAuthRoutes:
    """Test authentication routes."""
    
    def test_login_page(self, client):
        """Test login page loads."""
        response = client.get('/auth/login')
        assert response.status_code == 200
    
    def test_register_page(self, client):
        """Test register page loads."""
        response = client.get('/auth/register')
        assert response.status_code == 200
    
    def test_login_success(self, client, init_database):
        """Test successful login."""
        response = client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        }, follow_redirects=True)
        assert response.status_code == 200
    
    def test_login_failure(self, client):
        """Test failed login with wrong credentials."""
        response = client.post('/auth/login', data={
            'username': 'wronguser',
            'password': 'wrongpassword'
        }, follow_redirects=True)
        assert response.status_code == 200
    
    def test_register_success(self, client):
        """Test successful registration."""
        response = client.post('/auth/register', data={
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'NewPassword123!',
            'confirm_password': 'NewPassword123!',
            'first_name': 'New',
            'last_name': 'User'
        }, follow_redirects=True)
        assert response.status_code == 200


class TestPatientRoutes:
    """Test patient routes."""
    
    def test_patient_dashboard_requires_auth(self, client):
        """Test patient dashboard requires authentication."""
        response = client.get('/patient/dashboard')
        assert response.status_code == 302  # Redirect to login
    
    def test_patient_dashboard_authenticated(self, client, init_database):
        """Test patient dashboard with authenticated user."""
        # Login first
        client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        
        response = client.get('/patient/dashboard')
        assert response.status_code == 200
    
    def test_patient_profile(self, client, init_database):
        """Test patient profile page."""
        client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        
        response = client.get('/patient/profile')
        assert response.status_code == 200


class TestDoctorRoutes:
    """Test doctor routes."""
    
    def test_doctor_dashboard_requires_auth(self, client):
        """Test doctor dashboard requires authentication."""
        response = client.get('/doctor/dashboard')
        assert response.status_code == 302
    
    def test_doctor_dashboard_authenticated(self, client, init_database):
        """Test doctor dashboard with authenticated doctor."""
        client.post('/auth/login', data={
            'username': 'testdoctor',
            'password': 'DoctorPassword123!'
        })
        
        response = client.get('/doctor/dashboard')
        assert response.status_code == 200
    
    def test_doctor_appointments(self, client, init_database):
        """Test doctor appointments page."""
        client.post('/auth/login', data={
            'username': 'testdoctor',
            'password': 'DoctorPassword123!'
        })
        
        response = client.get('/doctor/appointments')
        assert response.status_code == 200


class TestAdminRoutes:
    """Test admin routes."""
    
    def test_admin_dashboard_requires_auth(self, client):
        """Test admin dashboard requires authentication."""
        response = client.get('/admin/dashboard')
        assert response.status_code == 302
    
    def test_admin_dashboard_requires_admin_role(self, client, init_database):
        """Test admin dashboard requires admin role."""
        client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        
        response = client.get('/admin/dashboard')
        # Should redirect or show forbidden
        assert response.status_code in [302, 403]


class TestAppointmentRoutes:
    """Test appointment routes."""
    
    def test_book_appointment_requires_auth(self, client):
        """Test booking appointment requires authentication."""
        response = client.post('/appointment/book', json={
            'doctor_id': 1,
            'date': '2024-01-15',
            'time': '10:00',
            'reason': 'Checkup'
        })
        assert response.status_code in [302, 401]
    
    def test_book_appointment_authenticated(self, client, init_database):
        """Test booking appointment with authenticated user."""
        data = init_database
        client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        
        response = client.post('/appointment/book', data={
            'doctor_id': data['doctor'].id,
            'date': '2024-01-15',
            'time': '10:00',
            'reason': 'Checkup'
        }, follow_redirects=True)
        assert response.status_code == 200


class TestAPIRoutes:
    """Test API routes."""
    
    def test_api_health_check(self, client):
        """Test API health check."""
        response = client.get('/api/v1/health')
        assert response.status_code == 200
    
    def test_api_requires_auth(self, client):
        """Test API endpoints require authentication."""
        response = client.get('/api/v1/patient/profile')
        assert response.status_code in [401, 302]


class TestErrorHandling:
    """Test error handling."""
    
    def test_404_page(self, client):
        """Test 404 error page."""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
    
    def test_403_page(self, client, init_database):
        """Test 403 forbidden page."""
        client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        
        response = client.get('/admin/dashboard')
        assert response.status_code in [302, 403]
