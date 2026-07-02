"""
app/services/email_service.py - Email Service

Utility service for sending transactional emails via Flask-Mail.

NOTE: Full implementation in Phase 3.
"""

from flask import current_app, render_template
from flask_mail import Message
from app.extensions import mail


class EmailService:
    """Sends transactional emails for appointments, password resets, etc."""

    @staticmethod
    def send(to: str, subject: str, body: str, html: str = None):
        """
        Send a generic email.

        Args:
            to (str): Recipient email address.
            subject (str): Email subject line.
            body (str): Plain-text email body.
            html (str): Optional HTML email body.
        """
        msg = Message(
            subject=subject,
            recipients=[to],
            body=body,
            html=html,
            sender=current_app.config.get('MAIL_DEFAULT_SENDER')
        )
        mail.send(msg)

    @staticmethod
    def send_password_reset(to: str, reset_url: str):
        """Send a password-reset link email."""
        # TODO: render from template in Phase 3
        body = f"Click the link to reset your password: {reset_url}"
        EmailService.send(to, 'Password Reset – Hospital Management System', body)

    @staticmethod
    def send_appointment_confirmation(to: str, appointment_details: dict):
        """Send an appointment confirmation email."""
        # TODO: render from template in Phase 3
        body = f"Your appointment has been confirmed: {appointment_details}"
        EmailService.send(to, 'Appointment Confirmed', body)

    @staticmethod
    def send_appointment_reminder(to: str, appointment_details: dict):
        """Send an appointment reminder email."""
        # TODO: render from template in Phase 3
        body = f"Reminder: Your appointment is coming up: {appointment_details}"
        EmailService.send(to, 'Appointment Reminder', body)
