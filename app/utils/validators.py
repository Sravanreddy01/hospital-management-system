"""
app/utils/validators.py - Custom Form Validators

Reusable WTForms validator classes and standalone validation functions.
"""

import re
from wtforms.validators import ValidationError


class StrongPassword:
    """
    WTForms validator that enforces a strong password policy:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """

    def __init__(self, message: str = None):
        self.message = message or (
            'Password must be at least 8 characters long and contain '
            'uppercase, lowercase, digit, and special character.'
        )

    def __call__(self, form, field):
        password = field.data or ''
        if len(password) < 8:
            raise ValidationError(self.message)
        if not re.search(r'[A-Z]', password):
            raise ValidationError(self.message)
        if not re.search(r'[a-z]', password):
            raise ValidationError(self.message)
        if not re.search(r'\d', password):
            raise ValidationError(self.message)
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise ValidationError(self.message)


class PhoneNumber:
    """
    WTForms validator that ensures the field contains a valid phone number.
    Accepts formats: +91XXXXXXXXXX, 91XXXXXXXXXX, or 10-digit local numbers.
    """

    def __init__(self, message: str = None):
        self.message = message or 'Enter a valid phone number.'

    def __call__(self, form, field):
        phone = (field.data or '').strip()
        pattern = r'^(\+91|91)?[6-9]\d{9}$'
        if phone and not re.match(pattern, phone):
            raise ValidationError(self.message)


def validate_age(value: int) -> bool:
    """
    Standalone validator: checks that age is within a realistic range.

    Args:
        value (int): Age in years.

    Returns:
        bool: True if valid, False otherwise.
    """
    return isinstance(value, int) and 0 <= value <= 150


def validate_blood_group(value: str) -> bool:
    """
    Standalone validator: checks that a blood group string is valid.

    Args:
        value (str): Blood group (e.g. 'A+', 'O-', 'AB+').

    Returns:
        bool: True if valid.
    """
    valid = {'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'}
    return value in valid
