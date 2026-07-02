"""
app/middlewares/error_middleware.py - Error Handling Middleware

Centralized error handling for the application including
custom exceptions, error logging, and standardized error responses.
"""

from flask import jsonify, current_app
from werkzeug.exceptions import HTTPException
import traceback
import logging
from datetime import datetime


class APIError(Exception):
    """Base class for API errors."""
    def __init__(self, message, status_code=500, payload=None):
        super().__init__()
        self.message = message
        self.status_code = status_code
        self.payload = payload

    def to_dict(self):
        rv = dict(self.payload or ())
        rv['message'] = self.message
        rv['status'] = 'error'
        rv['timestamp'] = datetime.utcnow().isoformat()
        return rv


class ValidationError(APIError):
    """Raised when request validation fails."""
    def __init__(self, message, payload=None):
        super().__init__(message, status_code=400, payload=payload)


class AuthenticationError(APIError):
    """Raised when authentication fails."""
    def __init__(self, message='Authentication failed', payload=None):
        super().__init__(message, status_code=401, payload=payload)


class AuthorizationError(APIError):
    """Raised when authorization fails."""
    def __init__(self, message='Insufficient permissions', payload=None):
        super().__init__(message, status_code=403, payload=payload)


class NotFoundError(APIError):
    """Raised when a resource is not found."""
    def __init__(self, message='Resource not found', payload=None):
        super().__init__(message, status_code=404, payload=payload)


class ConflictError(APIError):
    """Raised when there's a conflict with existing data."""
    def __init__(self, message='Resource conflict', payload=None):
        super().__init__(message, status_code=409, payload=payload)


class RateLimitError(APIError):
    """Raised when rate limit is exceeded."""
    def __init__(self, message='Rate limit exceeded', payload=None):
        super().__init__(message, status_code=429, payload=payload)


class DatabaseError(APIError):
    """Raised when database operation fails."""
    def __init__(self, message='Database operation failed', payload=None):
        super().__init__(message, status_code=500, payload=payload)


def handle_api_error(error):
    """
    Handle custom APIError exceptions.
    
    Returns JSON response with error details.
    """
    current_app.logger.error(f"API Error: {error.message}")
    
    response = jsonify(error.to_dict())
    response.status_code = error.status_code
    return response


def handle_http_error(error):
    """
    Handle HTTP exceptions.
    
    Returns JSON response with error details.
    """
    current_app.logger.error(f"HTTP Error: {error.code} - {error.description}")
    
    response = {
        'status': 'error',
        'message': error.description,
        'code': error.code,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    return jsonify(response), error.code


def handle_generic_error(error):
    """
    Handle unhandled exceptions.
    
    Logs the error and returns a generic error response.
    """
    current_app.logger.error(f"Unhandled Exception: {str(error)}")
    current_app.logger.error(traceback.format_exc())
    
    # In production, don't expose detailed error information
    if current_app.config.get('DEBUG'):
        message = str(error)
    else:
        message = 'An internal server error occurred'
    
    response = {
        'status': 'error',
        'message': message,
        'code': 500,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    return jsonify(response), 500


def register_error_handlers(app):
    """
    Register all error handlers with the Flask application.
    
    Args:
        app: Flask application instance
    """
    # Handle custom API errors
    app.register_error_handler(APIError, handle_api_error)
    
    # Handle HTTP exceptions
    app.register_error_handler(HTTPException, handle_http_error)
    
    # Handle all other exceptions
    app.register_error_handler(Exception, handle_generic_error)


# Apply error handling middleware
error_middleware = {
    'APIError': APIError,
    'ValidationError': ValidationError,
    'AuthenticationError': AuthenticationError,
    'AuthorizationError': AuthorizationError,
    'NotFoundError': NotFoundError,
    'ConflictError': ConflictError,
    'RateLimitError': RateLimitError,
    'DatabaseError': DatabaseError,
    'register_error_handlers': register_error_handlers
}
