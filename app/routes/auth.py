"""
app/routes/auth.py - Authentication Route Blueprint

Handles login, registration, logout, and password reset flows.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.forms.auth_forms import LoginForm, RegistrationForm, ForgotPasswordForm, ResetPasswordForm

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login page."""
    if current_user.is_authenticated:
        return redirect(url_for('public.index'))
    form = LoginForm()
    return render_template('auth/login.html', title='Login', form=form)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Patient self-registration page."""
    if current_user.is_authenticated:
        return redirect(url_for('public.index'))
    form = RegistrationForm()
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
