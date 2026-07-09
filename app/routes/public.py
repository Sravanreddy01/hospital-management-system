"""
app/routes/public.py - Public Route Blueprint

Handles all publicly accessible pages: home, about, departments,
doctors listing, services, contact, and emergency information.
"""

from flask import Blueprint, render_template, jsonify
from urllib.parse import urlparse
import socket
import os
from app import db

public_bp = Blueprint('public', __name__)


@public_bp.route('/')
@public_bp.route('/home')
def index():
    """Public landing / home page."""
    return render_template('public/index.html', title='Home')


@public_bp.route('/about')
def about():
    """About the hospital page."""
    return render_template('public/about.html', title='About Us')


@public_bp.route('/departments')
def departments():
    """Departments listing page."""
    return render_template('public/departments.html', title='Departments')


@public_bp.route('/doctors')
def doctors():
    """Public doctors listing page."""
    return render_template('public/doctors.html', title='Our Doctors')


@public_bp.route('/services')
def services():
    """Services offered page."""
    return render_template('public/services.html', title='Our Services')


@public_bp.route('/contact')
def contact():
    """Contact us page."""
    return render_template('public/contact.html', title='Contact Us')


@public_bp.route('/emergency')
def emergency():
    """Emergency information page."""
    return render_template('public/emergency.html', title='Emergency')


@public_bp.route('/health')
def health_check():
    """Health check endpoint for monitoring and load balancers."""
    try:
        # Check database connection
        db.session.execute(db.text('SELECT 1'))
        db_status = 'healthy'
    except Exception as e:
        db_status = f'unhealthy: {str(e)}'
    
    redis_status = 'not-configured'
    redis_url = os.getenv('REDIS_URL')
    if redis_url:
        try:
            parsed = urlparse(redis_url)
            host = parsed.hostname or 'localhost'
            port = parsed.port or 6379
            with socket.create_connection((host, port), timeout=2):
                redis_status = 'healthy'
        except Exception as e:
            redis_status = f'unhealthy: {str(e)}'

    overall_healthy = db_status == 'healthy' and redis_status in ('healthy', 'not-configured')
    health_data = {
        'status': 'healthy' if overall_healthy else 'degraded',
        'service': 'Hospital Management System',
        'version': '1.0.0',
        'database': db_status,
        'dependencies': {
            'mysql': db_status,
            'redis': redis_status
        }
    }
    
    status_code = 200 if overall_healthy else 503
    return jsonify(health_data), status_code
