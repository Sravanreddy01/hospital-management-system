"""
app/middlewares/auth_middleware.py - Authentication Middleware

Handles authentication checks, role-based access control,
and session validation for protected routes.
"""

from functools import wraps
from flask import request, jsonify, current_app
from flask_login import current_user
from app.models import User, Role


def require_auth(f):
    """
    Decorator to require authentication for a route.
    
    Returns 401 if user is not authenticated.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({
                'error': 'Authentication required',
                'message': 'You must be logged in to access this resource'
            }), 401
        return f(*args, **kwargs)
    return decorated_function


def require_role(*roles):
    """
    Decorator to require specific user roles for a route.
    
    Args:
        *roles: List of allowed roles (e.g., 'admin', 'doctor', 'patient')
    
    Returns 403 if user doesn't have required role.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return jsonify({
                    'error': 'Authentication required',
                    'message': 'You must be logged in to access this resource'
                }), 401
            
            if current_user.role not in roles:
                return jsonify({
                    'error': 'Insufficient permissions',
                    'message': f'You need one of these roles: {", ".join(roles)}'
                }), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def require_admin(f):
    """
    Decorator to require admin role.
    
    Convenience wrapper for require_role('admin').
    """
    return require_role('admin')(f)


def require_doctor(f):
    """
    Decorator to require doctor role.
    
    Convenience wrapper for require_role('doctor').
    """
    return require_role('doctor')(f)


def require_patient(f):
    """
    Decorator to require patient role.
    
    Convenience wrapper for require_role('patient').
    """
    return require_role('patient')(f)


def validate_session(f):
    """
    Middleware to validate session and check for session expiry.
    
    Returns 401 if session is invalid or expired.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({
                'error': 'Invalid session',
                'message': 'Your session has expired. Please log in again.'
            }), 401
        
        # Additional session validation logic can be added here
        # e.g., check IP address, user agent, session timeout
        
        return f(*args, **kwargs)
    return decorated_function


def check_resource_ownership(resource_model, resource_id_param='id'):
    """
    Decorator to check if user owns or has access to a resource.
    
    Args:
        resource_model: The SQLAlchemy model class
        resource_id_param: The parameter name for the resource ID
    
    Returns 403 if user doesn't have access to the resource.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return jsonify({
                    'error': 'Authentication required',
                    'message': 'You must be logged in to access this resource'
                }), 401
            
            resource_id = kwargs.get(resource_id_param) or request.view_args.get(resource_id_param)
            
            if not resource_id:
                return jsonify({
                    'error': 'Invalid request',
                    'message': 'Resource ID not provided'
                }), 400
            
            resource = resource_model.query.get(resource_id)
            
            if not resource:
                return jsonify({
                    'error': 'Resource not found',
                    'message': 'The requested resource does not exist'
                }), 404
            
            # Admin can access all resources
            if current_user.role == 'admin':
                return f(*args, **kwargs)
            
            # Check ownership based on user role
            if current_user.role == 'patient':
                if hasattr(resource, 'patient_id') and resource.patient_id != current_user.patient.id:
                    return jsonify({
                        'error': 'Access denied',
                        'message': 'You do not have permission to access this resource'
                    }), 403
            elif current_user.role == 'doctor':
                if hasattr(resource, 'doctor_id') and resource.doctor_id != current_user.doctor.id:
                    return jsonify({
                        'error': 'Access denied',
                        'message': 'You do not have permission to access this resource'
                    }), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


# Apply authentication middleware to all routes
auth_middleware = {
    'require_auth': require_auth,
    'require_role': require_role,
    'require_admin': require_admin,
    'require_doctor': require_doctor,
    'require_patient': require_patient,
    'validate_session': validate_session,
    'check_resource_ownership': check_resource_ownership
}
