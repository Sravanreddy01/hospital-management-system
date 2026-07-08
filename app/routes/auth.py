"""
app/routes/auth.py - Authentication Route Blueprint

Handles login, registration, logout, and password reset flows.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.forms.auth_forms import LoginForm, RegistrationForm, ForgotPasswordForm, ResetPasswordForm
from app.extensions import db
from app.models import Role, User

auth_bp = Blueprint('auth', __name__)


def _dashboard_for(user):
    role_name = user.role.name.lower() if user.role else ''
    if role_name == 'admin':
        return 'admin.dashboard'
    if role_name == 'doctor':
        return 'doctor.dashboard'
    if role_name == 'staff':
        return 'staff.dashboard'
    return 'patient.dashboard'


def _safe_next_url():
    next_page = request.args.get('next')
    if next_page and next_page.startswith('/'):
        return next_page
    return None


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login page."""
    if current_user.is_authenticated:
        return redirect(url_for(_dashboard_for(current_user)))
    form = LoginForm()
    if form.validate_on_submit() or (request.method == 'POST' and request.form.get('username')):
        identifier = (request.form.get('email') or request.form.get('username') or '').lower()
        password = form.password.data or request.form.get('password')
        
        from app.services.auth_service import AuthService
        user = AuthService.authenticate(identifier, password)
        
        if user:
            login_user(user, remember=form.remember_me.data)
            flash('You are logged in successfully.', 'success')
            return redirect(_safe_next_url() or url_for(_dashboard_for(user)))
        flash('Invalid email or password.', 'danger')
    return render_template('auth/login.html', title='Login', form=form)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Patient self-registration page."""
    if current_user.is_authenticated:
        return redirect(url_for(_dashboard_for(current_user)))
    form = RegistrationForm()
    if form.validate_on_submit():
        from app.services.auth_service import AuthService
        
        try:
            user = AuthService.register_patient({
                'email': form.email.data,
                'password': form.password.data,
                'first_name': form.first_name.data.strip(),
                'last_name': form.last_name.data.strip(),
                'phone': form.phone.data.strip() if form.phone.data else None,
            })
            flash('Your account has been created. You can log in now.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'danger')
            
    return render_template('auth/register.html', title='Register', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    """Log out the current user and redirect to home."""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('public.index'))


@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    """Password reset request page."""
    form = ForgotPasswordForm()
    return render_template('auth/forgot_password.html', title='Forgot Password', form=form)


@auth_bp.route('/reset-password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    """Password reset page (accessed via emailed token)."""
    form = ResetPasswordForm()
    return render_template('auth/reset_password.html', title='Reset Password', token=token, form=form)
