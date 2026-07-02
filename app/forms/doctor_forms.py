"""
app/forms/doctor_forms.py - Doctor Forms

WTForms for doctor profile editing and schedule management.
"""

from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, SelectField, TextAreaField, IntegerField, SubmitField, TimeField
from wtforms.validators import DataRequired, Email, Length, Optional, NumberRange
from app.utils.validators import PhoneNumber


class DoctorProfileForm(FlaskForm):
    """Edit doctor profile and professional details."""
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=100)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[Optional(), PhoneNumber()])
    specialization = StringField('Specialization', validators=[Optional(), Length(max=200)])
    qualification = StringField('Qualifications', validators=[Optional(), Length(max=500)])
    experience_years = IntegerField(
        'Years of Experience',
        validators=[Optional(), NumberRange(min=0, max=70)]
    )
    consultation_fee = IntegerField('Consultation Fee (₹)', validators=[Optional(), NumberRange(min=0)])
    bio = TextAreaField('Professional Bio', validators=[Optional(), Length(max=2000)])
    profile_picture = FileField(
        'Profile Picture',
        validators=[Optional(), FileAllowed(['jpg', 'jpeg', 'png'], 'Images only.')]
    )
    submit = SubmitField('Update Profile')


class DoctorScheduleForm(FlaskForm):
    """Set weekly availability slots."""
    day_of_week = SelectField(
        'Day',
        choices=[
            ('0', 'Monday'), ('1', 'Tuesday'), ('2', 'Wednesday'),
            ('3', 'Thursday'), ('4', 'Friday'), ('5', 'Saturday'), ('6', 'Sunday')
        ],
        validators=[DataRequired()]
    )
    start_time = TimeField('Start Time', validators=[DataRequired()])
    end_time = TimeField('End Time', validators=[DataRequired()])
    max_appointments = IntegerField(
        'Max Appointments per Slot',
        validators=[DataRequired(), NumberRange(min=1, max=50)]
    )
    submit = SubmitField('Save Schedule')
