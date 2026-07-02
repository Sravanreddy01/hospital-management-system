"""
app/forms/auth_forms.py - Authentication Forms

WTForms for login, registration, and password reset.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from app.models import User
from app.utils.validators import StrongPassword


class LoginForm(FlaskForm):
    """User login form."""
    email = StringField(
        'Email Address',
        validators=[DataRequired(), Email()],
        render_kw={'placeholder': 'Enter your email', 'autofocus': True}
    )
    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(min=6)],
        render_kw={'placeholder': 'Enter your password'}
    )
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')


class RegistrationForm(FlaskForm):
    """Patient self-registration form."""
    first_name = StringField(
        'First Name',
        validators=[DataRequired(), Length(min=2, max=100)],
        render_kw={'placeholder': 'First name'}
    )
    last_name = StringField(
        'Last Name',
        validators=[DataRequired(), Length(min=2, max=100)],
        render_kw={'placeholder': 'Last name'}
    )
    email = StringField(
        'Email Address',
        validators=[DataRequired(), Email()],
        render_kw={'placeholder': 'Email address'}
    )
    phone = StringField(
        'Phone Number',
        validators=[Length(max=20)],
        render_kw={'placeholder': 'Phone number'}
    )
    password = PasswordField(
        'Password',
        validators=[DataRequired(), StrongPassword()],
        render_kw={'placeholder': 'Create a strong password'}
    )
    confirm_password = PasswordField(
        'Confirm Password',
        validators=[DataRequired(), EqualTo('password', message='Passwords must match.')],
        render_kw={'placeholder': 'Confirm your password'}
    )
    submit = SubmitField('Create Account')

    def validate_email(self, email):
        """Keep self-registration emails unique."""
        if User.query.filter_by(email=email.data.lower()).first():
            raise ValidationError('Please use a different email address.')


class ForgotPasswordForm(FlaskForm):
    """Forgot password – request a reset link."""
    email = StringField(
        'Email Address',
        validators=[DataRequired(), Email()],
        render_kw={'placeholder': 'Enter your registered email'}
    )
    submit = SubmitField('Send Reset Link')


class ResetPasswordForm(FlaskForm):
    """Reset password using token from email."""
    password = PasswordField(
        'New Password',
        validators=[DataRequired(), StrongPassword()],
        render_kw={'placeholder': 'New password'}
    )
    confirm_password = PasswordField(
        'Confirm New Password',
        validators=[DataRequired(), EqualTo('password', message='Passwords must match.')],
        render_kw={'placeholder': 'Confirm new password'}
    )
    submit = SubmitField('Reset Password')
