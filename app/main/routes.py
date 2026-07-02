from flask import render_template, current_app
from app.main import bp

@bp.route('/')
@bp.route('/index')
def index():
    """Home page route"""
    return render_template('main/index.html', title='Home')

@bp.route('/about')
def about():
    """About page route"""
    return render_template('main/about.html', title='About Hospital')

@bp.route('/departments')
def departments():
    """Departments page route"""
    return render_template('main/departments.html', title='Departments')

@bp.route('/doctors')
def doctors():
    """Doctors page route"""
    return render_template('main/doctors.html', title='Our Doctors')

@bp.route('/contact')
def contact():
    """Contact page route"""
    return render_template('main/contact.html', title='Contact Us')

@bp.route('/faq')
def faq():
    """FAQ page route"""
    return render_template('main/faq.html', title='Frequently Asked Questions')