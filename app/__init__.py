"""
app/__init__.py - Flask Application Factory

This module creates and configures the Flask application instance.
"""

import logging
from logging.handlers import RotatingFileHandler
import os
import secrets
from flask import Flask
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from prometheus_flask_exporter import PrometheusMetrics
from werkzeug.middleware.proxy_fix import ProxyFix
from app.config import config_by_name
from app.extensions import db, login_manager, migrate, mail, csrf
from app.middlewares.error_middleware import register_error_handlers
from app.middlewares.logging_middleware import setup_request_logging

def create_app(config_name='development'):
    """
    Application Factory Pattern
    
    Args:
        config_name (str): Configuration environment name
        
    Returns:
        Flask: Configured Flask application instance
    """
    
    app = Flask(__name__)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)
    
    # Load configuration
    app.config.from_object(config_by_name[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    csrf.init_app(app)
    PrometheusMetrics(app)

    @app.route('/metrics')
    def metrics():
        return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

    @app.route('/api/v1/health')
    def api_health():
        return {'status': 'healthy', 'service': app.config.get('APP_NAME', 'Hospital Management System')}

    @app.route('/api/v1/patient/profile')
    def api_patient_profile():
        return {'message': 'Authentication required'}, 401
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models import User
        return User.query.get(int(user_id))
    
    # Register blueprints
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Setup request logging
    setup_request_logging(app)
    
    # Setup logging
    setup_logging(app)
    setup_security_headers(app)
    
    # Create tables and seed data
    with app.app_context():
        db.create_all()
        
        from app.models import Role, User, Staff
        
        # Seed Roles
        for role_name in ['admin', 'staff', 'doctor', 'patient']:
            if not Role.query.filter_by(name=role_name).first():
                db.session.add(Role(name=role_name, description=f"{role_name.capitalize()} Role"))
        db.session.commit()
        
        seed_defaults = app.config.get('SEED_DEFAULT_USERS', False) or os.getenv('SEED_DEFAULT_USERS', 'false').lower() == 'true'

        # Seed Admin User
        admin_role = Role.query.filter_by(name='admin').first()
        if seed_defaults and not User.query.filter_by(email='admin@hospital.com').first():
            admin_user = User(
                username='admin',
                email='admin@hospital.com',
                first_name='System',
                last_name='Admin',
                role_id=admin_role.id
            )
            admin_user.set_password(os.getenv('DEFAULT_ADMIN_PASSWORD', 'Admin@test123'))
            admin_user.is_verified = True
            admin_user.is_active = True
            db.session.add(admin_user)
            db.session.commit()
        elif seed_defaults:
            # Ensure existing admin is active and verified
            existing_admin = User.query.filter_by(email='admin@hospital.com').first()
            if existing_admin:
                existing_admin.is_verified = True
                existing_admin.is_active = True
                existing_admin.set_password(os.getenv('DEFAULT_ADMIN_PASSWORD', 'Admin@test123'))
                db.session.commit()

        # Seed Staff User
        staff_role = Role.query.filter_by(name='staff').first()
        if seed_defaults and not User.query.filter_by(email='staff@hospital.com').first():
            staff_user = User(
                username='staff',
                email='staff@hospital.com',
                first_name='Front',
                last_name='Desk',
                role_id=staff_role.id
            )
            staff_user.set_password(os.getenv('DEFAULT_STAFF_PASSWORD', 'Staff@test123'))
            staff_user.is_verified = True
            staff_user.is_active = True
            db.session.add(staff_user)
            db.session.commit()

            # Create corresponding Staff record
            from datetime import date as _date
            staff_record = Staff(
                employee_id='EMP-001',
                user_id=staff_user.id,
                first_name='Front',
                last_name='Desk',
                position='Receptionist',
                hire_date=_date.today()
            )
            db.session.add(staff_record)
            db.session.commit()
        elif seed_defaults:
            existing_staff = User.query.filter_by(email='staff@hospital.com').first()
            if existing_staff:
                existing_staff.is_verified = True
                existing_staff.is_active = True
                existing_staff.set_password(os.getenv('DEFAULT_STAFF_PASSWORD', 'Staff@test123'))
                db.session.commit()

        # Seed demo patient for dashboard testing
        patient_role = Role.query.filter_by(name='patient').first()
        if seed_defaults and not User.query.filter_by(email='patient@hospital.com').first():
            from app.models import Patient
            demo_patient_user = User(
                username='patient',
                email='patient@hospital.com',
                first_name='Demo',
                last_name='Patient',
                role_id=patient_role.id
            )
            demo_patient_user.set_password(os.getenv('DEFAULT_PATIENT_PASSWORD', 'Patient@test123'))
            demo_patient_user.is_verified = True
            demo_patient_user.is_active = True
            db.session.add(demo_patient_user)
            db.session.flush()
            db.session.add(Patient(
                user_id=demo_patient_user.id,
                medical_record_number='MRN-DEMO-001',
                first_name='Demo',
                last_name='Patient'
            ))
            db.session.commit()
        elif seed_defaults:
            from app.models import Patient
            existing_patient_user = User.query.filter_by(email='patient@hospital.com').first()
            if existing_patient_user:
                existing_patient_user.is_verified = True
                existing_patient_user.is_active = True
                existing_patient_user.set_password(os.getenv('DEFAULT_PATIENT_PASSWORD', 'Patient@test123'))
                if not Patient.query.filter_by(user_id=existing_patient_user.id).first():
                    db.session.add(Patient(
                        user_id=existing_patient_user.id,
                        medical_record_number='MRN-DEMO-001',
                        first_name='Demo',
                        last_name='Patient'
                    ))
                db.session.commit()
    
    return app


def register_blueprints(app):
    """Register all application blueprints"""
    
    from app.routes import (
        public_bp, auth_bp, patient_bp, doctor_bp, admin_bp, staff_bp,
        appointment_bp, medical_record_bp, billing_bp, lab_bp, pharmacy_bp, reports_bp
    )
    
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(patient_bp, url_prefix='/patient')
    app.register_blueprint(doctor_bp, url_prefix='/doctor')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(staff_bp, url_prefix='/staff')
    app.register_blueprint(appointment_bp, url_prefix='/appointment')
    app.register_blueprint(medical_record_bp, url_prefix='/medical-record')
    app.register_blueprint(billing_bp, url_prefix='/billing')
    app.register_blueprint(lab_bp, url_prefix='/lab')
    app.register_blueprint(pharmacy_bp, url_prefix='/pharmacy')
    app.register_blueprint(reports_bp, url_prefix='/reports')


def register_error_handlers(app):
    """Register error handlers"""
    
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 errors"""
        return {
            'message': 'Page not found',
            'error': 404
        }, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        db.session.rollback()
        return {
            'message': 'Internal server error',
            'error': 500
        }, 500
    
    @app.errorhandler(403)
    def forbidden_error(error):
        """Handle 403 errors"""
        return {
            'message': 'Access forbidden',
            'error': 403
        }, 403


def setup_logging(app):
    """Setup application logging"""
    
    if not app.debug and not app.testing:
        # Create logs directory if it doesn't exist
        if not os.path.exists('logs'):
            os.mkdir('logs')
        
        # Configure file handler
        file_handler = RotatingFileHandler(
            'logs/app.log',
            maxBytes=10240000,  # 10MB
            backupCount=10
        )
        
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
        app.logger.info('Hospital Management System startup')


def setup_security_headers(app):
    """Add baseline browser security headers for local and AWS deployments."""

    @app.after_request
    def add_security_headers(response):
        response.headers.setdefault('X-Content-Type-Options', 'nosniff')
        response.headers.setdefault('X-Frame-Options', 'SAMEORIGIN')
        response.headers.setdefault('Referrer-Policy', 'strict-origin-when-cross-origin')
        response.headers.setdefault(
            'Permissions-Policy',
            'camera=(), microphone=(), geolocation=()'
        )
        if not app.debug:
            response.headers.setdefault(
                'Strict-Transport-Security',
                'max-age=31536000; includeSubDomains; preload'
            )
        return response
