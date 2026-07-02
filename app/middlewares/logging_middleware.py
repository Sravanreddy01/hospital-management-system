"""
app/middlewares/logging_middleware.py - Logging Middleware

Handles request/response logging, activity logging,
and audit trail generation for the application.
"""

import logging
import time
from flask import request, g, current_app
from functools import wraps
from datetime import datetime
from app import db
from app.models import ActivityLog, User


def setup_request_logging(app):
    """
    Setup request/response logging for the application.
    
    Logs all incoming requests with relevant information.
    
    Args:
        app: Flask application instance
    """
    
    @app.before_request
    def before_request():
        """Log request before processing."""
        g.start_time = time.time()
        g.request_id = request.headers.get('X-Request-ID', str(int(time.time() * 1000)))
        
        current_app.logger.info(
            f"Request {g.request_id} - {request.method} {request.path} "
            f"from {request.remote_addr}"
        )
    
    @app.after_request
    def after_request(response):
        """Log response after processing."""
        if hasattr(g, 'start_time'):
            duration = time.time() - g.start_time
            response.headers['X-Request-ID'] = g.request_id
            response.headers['X-Response-Time'] = f"{duration:.3f}s"
            
            current_app.logger.info(
                f"Response {g.request_id} - Status: {response.status_code} "
                f"Duration: {duration:.3f}s"
            )
        
        return response
    
    @app.teardown_request
    def teardown_request(exception=None):
        """Clean up after request."""
        if exception:
            current_app.logger.error(
                f"Request {getattr(g, 'request_id', 'unknown')} failed: {str(exception)}"
            )


def log_activity(action, entity_type=None, entity_id=None, description=None):
    """
    Log user activity to the database.
    
    Args:
        action: The action performed (CREATE, UPDATE, DELETE, LOGIN, LOGOUT, etc.)
        entity_type: Type of entity affected
        entity_id: ID of entity affected
        description: Additional description of the activity
    """
    try:
        from flask_login import current_user
        
        activity_log = ActivityLog(
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            description=description,
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent'),
            timestamp=datetime.utcnow(),
            user_id=current_user.id if current_user.is_authenticated else None
        )
        
        db.session.add(activity_log)
        db.session.commit()
        
    except Exception as e:
        current_app.logger.error(f"Failed to log activity: {str(e)}")
        db.session.rollback()


def log_user_activity(f):
    """
    Decorator to automatically log user activity for route handlers.
    
    Automatically logs the action based on the HTTP method and route.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        from flask_login import current_user
        
        # Determine action based on HTTP method
        method_to_action = {
            'POST': 'CREATE',
            'PUT': 'UPDATE',
            'PATCH': 'UPDATE',
            'DELETE': 'DELETE',
            'GET': 'VIEW'
        }
        
        action = method_to_action.get(request.method, 'ACCESS')
        entity_type = request.endpoint.split('.')[-1] if request.endpoint else None
        
        try:
            result = f(*args, **kwargs)
            
            # Log successful activity
            if current_user.is_authenticated:
                log_activity(
                    action=action,
                    entity_type=entity_type,
                    description=f"{action} on {entity_type}"
                )
            
            return result
            
        except Exception as e:
            # Log failed activity
            if current_user.is_authenticated:
                log_activity(
                    action=f"{action}_FAILED",
                    entity_type=entity_type,
                    description=f"{action} failed on {entity_type}: {str(e)}"
                )
            raise
    
    return decorated_function


def log_login(user):
    """
    Log user login activity.
    
    Args:
        user: The user object that logged in
    """
    log_activity(
        action='LOGIN',
        entity_type='User',
        entity_id=user.id,
        description=f"User {user.username} logged in"
    )


def log_logout(user):
    """
    Log user logout activity.
    
    Args:
        user: The user object that logged out
    """
    log_activity(
        action='LOGOUT',
        entity_type='User',
        entity_id=user.id,
        description=f"User {user.username} logged out"
    )


def log_api_call(f):
    """
    Decorator to log API calls with detailed information.
    
    Logs request parameters, response status, and execution time.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        
        # Log request details
        current_app.logger.info(
            f"API Call: {request.method} {request.path} "
            f"Params: {dict(request.args)} "
            f"Body: {request.get_json() if request.is_json else 'N/A'}"
        )
        
        try:
            result = f(*args, **kwargs)
            duration = time.time() - start_time
            
            # Log successful response
            current_app.logger.info(
                f"API Response: {request.method} {request.path} "
                f"Status: {getattr(result, 'status_code', 200)} "
                f"Duration: {duration:.3f}s"
            )
            
            return result
            
        except Exception as e:
            duration = time.time() - start_time
            
            # Log error
            current_app.logger.error(
                f"API Error: {request.method} {request.path} "
                f"Error: {str(e)} "
                f"Duration: {duration:.3f}s"
            )
            raise
    
    return decorated_function


class RequestLoggingMiddleware:
    """
    WSGI middleware for request logging.
    
    Can be used as an alternative to Flask's before/after request hooks.
    """
    
    def __init__(self, app):
        self.app = app
        self.logger = logging.getLogger(__name__)
    
    def __call__(self, environ, start_response):
        """
        Process request and log information.
        
        Args:
            environ: WSGI environment dictionary
            start_response: WSGI start_response callable
        """
        start_time = time.time()
        
        def logging_start_response(status, response_headers, exc_info=None):
            """Log response and call original start_response."""
            duration = time.time() - start_time
            self.logger.info(
                f"WSGI Request: {environ.get('REQUEST_METHOD')} {environ.get('PATH_INFO')} "
                f"Status: {status} Duration: {duration:.3f}s"
            )
            return start_response(status, response_headers, exc_info)
        
        return self.app(environ, logging_start_response)


# Apply logging middleware
logging_middleware = {
    'setup_request_logging': setup_request_logging,
    'log_activity': log_activity,
    'log_user_activity': log_user_activity,
    'log_login': log_login,
    'log_logout': log_logout,
    'log_api_call': log_api_call,
    'RequestLoggingMiddleware': RequestLoggingMiddleware
}
