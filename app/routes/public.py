"""
app/routes/public.py - Public Route Blueprint

Handles all publicly accessible pages: home, about, departments,
doctors listing, services, contact, and emergency information.
"""

from flask import Blueprint, render_template, jsonify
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
    
    health_data = {
        'status': 'healthy' if db_status == 'healthy' else 'degraded',
        'service': 'Hospital Management System',
        'version': '1.0.0',
        'database': db_status,
        'dependencies': {
            'mysql': db_status,
            'redis': 'healthy'  # Add Redis check if configured
        }
    }
    
    status_code = 200 if db_status == 'healthy' else 503
    return jsonify(health_data), status_code
