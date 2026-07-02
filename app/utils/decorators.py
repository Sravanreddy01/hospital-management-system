"""
app/utils/decorators.py - Custom Route Decorators

Role-based access control decorators for protecting routes.
"""

from functools import wraps
from flask import abort
from flask_login import current_user


def admin_required(f):
    """
    Decorator: Allows access only to users with the 'admin' role.
    Returns 403 Forbidden for unauthorized users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(403)
        if not hasattr(current_user, 'role') or current_user.role.name != 'admin':
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def doctor_required(f):
    """
    Decorator: Allows access only to users with the 'doctor' role.
    Returns 403 Forbidden for unauthorized users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(403)
        if not hasattr(current_user, 'role') or current_user.role.name not in ('doctor', 'admin'):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def patient_required(f):
    """
    Decorator: Allows access only to users with the 'patient' role.
    Returns 403 Forbidden for unauthorized users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(403)
        if not hasattr(current_user, 'role') or current_user.role.name not in ('patient', 'admin'):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def staff_required(f):
    """
    Decorator: Allows access only to users with 'staff' or 'admin' role.
    Returns 403 Forbidden for unauthorized users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(403)
        allowed = ('staff', 'admin', 'doctor')
        if not hasattr(current_user, 'role') or current_user.role.name not in allowed:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function
