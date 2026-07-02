"""
app/forms/appointment_forms.py - Appointment Forms

WTForms for booking, updating, and cancelling appointments.
"""

from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, TimeField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional, Length


class BookAppointmentForm(FlaskForm):
    """Book a new appointment with a doctor."""
    doctor_id = SelectField('Select Doctor', coerce=int, validators=[DataRequired()])
    department_id = SelectField('Department', coerce=int, validators=[Optional()])
    appointment_date = DateField('Appointment Date', validators=[DataRequired()])
    appointment_time = TimeField('Preferred Time', validators=[DataRequired()])
    reason = TextAreaField(
        'Reason for Visit',
        validators=[DataRequired(), Length(min=5, max=500)],
        render_kw={'placeholder': 'Briefly describe your symptoms or reason for visit'}
    )
    submit = SubmitField('Book Appointment')


class RescheduleAppointmentForm(FlaskForm):
    """Reschedule an existing appointment."""
    appointment_date = DateField('New Date', validators=[DataRequired()])
    appointment_time = TimeField('New Time', validators=[DataRequired()])
    reason = TextAreaField(
        'Reason for Rescheduling',
        validators=[Optional(), Length(max=300)]
    )
    submit = SubmitField('Reschedule')


class CancelAppointmentForm(FlaskForm):
    """Cancel an appointment with an optional reason."""
    reason = TextAreaField(
        'Cancellation Reason',
        validators=[Optional(), Length(max=300)],
        render_kw={'placeholder': 'Optional: explain why you are cancelling'}
    )
    submit = SubmitField('Cancel Appointment')
