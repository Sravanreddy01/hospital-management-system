"""
app/services/auth_service.py - Authentication Service

Business logic for user authentication: login, registration,
token generation for password reset, and session management.
"""

from app.extensions import db
from app.models import User, Role, Patient
import secrets

class AuthService:
    """
    Handles all authentication-related business logic.
    """

    @staticmethod
    def authenticate(identifier: str, password: str):
        """
        Verify credentials and return the matching User, or None.
        Accepts email or username as identifier.
        """
        identifier = identifier.lower().strip()
        # Try email first, then username
        user = User.query.filter_by(email=identifier).first()
        if not user:
            user = User.query.filter_by(username=identifier).first()
        if user and user.is_active and user.check_password(password):
            return user
        return None

    @staticmethod
    def register_patient(data: dict):
        """
        Create a new patient account from registration form data.
        """
        patient_role = Role.query.filter_by(name='patient').first()
        if not patient_role:
            patient_role = Role(name='patient', description='Patient role')
            db.session.add(patient_role)
            db.session.flush()

        # Generate unique username
        email = data.get('email', '').lower()
        base_username = email.split('@')[0]
        username = base_username
        suffix = 1
        while User.query.filter_by(username=username).first():
            suffix += 1
            username = f"{base_username}{suffix}"

        user = User(
            username=username,
            email=email,
            password=data.get('password'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            role_id=patient_role.id,
            phone=data.get('phone')
        )
        user.is_verified = True
        db.session.add(user)
        db.session.flush()

        patient = Patient(
            user_id=user.id,
            first_name=user.first_name,
            last_name=user.last_name,
            date_of_birth=data.get('date_of_birth'),
            gender=data.get('gender')
        )
        db.session.add(patient)
        db.session.commit()
        return user

    @staticmethod
    def generate_reset_token(email: str) -> str:
        """
        Generate a time-limited password-reset token for the given email.
        """
        user = User.query.filter_by(email=email.lower()).first()
        if user:
            # Simple token implementation for now
            return secrets.token_urlsafe(32)
        return None

    @staticmethod
    def reset_password(token: str, new_password: str) -> bool:
        """
        Verify a reset token and update the user's password.
        """
        # Simple placeholder implementation
        return False
