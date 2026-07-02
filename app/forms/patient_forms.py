"""
app/forms/patient_forms.py - Patient Forms

WTForms for patient profile editing and feedback submission.
"""

from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, SelectField, DateField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional
from app.utils.validators import PhoneNumber
from app.utils.constants import BLOOD_GROUPS, GENDERS


class PatientProfileForm(FlaskForm):
    """Edit patient profile details."""
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=100)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[Optional(), PhoneNumber()])
    date_of_birth = DateField('Date of Birth', validators=[Optional()])
    gender = SelectField(
        'Gender',
        choices=[(g, g.title()) for g in GENDERS],
        validators=[Optional()]
    )
    blood_group = SelectField(
        'Blood Group',
        choices=[('', 'Select')] + [(bg, bg) for bg in BLOOD_GROUPS],
        validators=[Optional()]
    )
    address = TextAreaField('Address', validators=[Optional(), Length(max=500)])
    emergency_contact_name = StringField('Emergency Contact Name', validators=[Optional(), Length(max=200)])
    emergency_contact_phone = StringField('Emergency Contact Phone', validators=[Optional(), PhoneNumber()])
    profile_picture = FileField(
        'Profile Picture',
        validators=[Optional(), FileAllowed(['jpg', 'jpeg', 'png'], 'Images only.')]
    )
    submit = SubmitField('Update Profile')


class FeedbackForm(FlaskForm):
    """Patient feedback submission."""
    subject = StringField('Subject', validators=[DataRequired(), Length(max=200)])
    message = TextAreaField('Message', validators=[DataRequired(), Length(min=10, max=2000)])
    rating = SelectField(
        'Rating',
        choices=[('5', '⭐⭐⭐⭐⭐ Excellent'), ('4', '⭐⭐⭐⭐ Good'),
                 ('3', '⭐⭐⭐ Average'), ('2', '⭐⭐ Poor'), ('1', '⭐ Very Poor')],
        validators=[DataRequired()]
    )
    submit = SubmitField('Submit Feedback')
