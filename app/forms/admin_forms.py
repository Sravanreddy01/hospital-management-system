"""
app/forms/admin_forms.py - Admin Forms

WTForms for admin operations: adding doctors, managing departments,
rooms, medicines, and system settings.
"""

from flask_wtf import FlaskForm
from wtforms import (
    StringField, SelectField, IntegerField, FloatField,
    TextAreaField, BooleanField, SubmitField, DateField
)
from wtforms.validators import DataRequired, Email, Optional, Length, NumberRange
from app.utils.validators import PhoneNumber
from app.utils.constants import ROOM_TYPES, GENDERS


class AddDoctorForm(FlaskForm):
    """Admin form to add a new doctor account."""
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=100)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[Optional(), PhoneNumber()])
    department_id = SelectField('Department', coerce=int, validators=[DataRequired()])
    specialization = StringField('Specialization', validators=[Optional(), Length(max=200)])
    qualification = StringField('Qualifications', validators=[Optional(), Length(max=500)])
    experience_years = IntegerField(
        'Years of Experience',
        validators=[Optional(), NumberRange(min=0, max=70)]
    )
    consultation_fee = FloatField(
        'Consultation Fee (₹)',
        validators=[Optional(), NumberRange(min=0)]
    )
    submit = SubmitField('Add Doctor')


class DepartmentForm(FlaskForm):
    """Create or edit a hospital department."""
    name = StringField('Department Name', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[Optional(), Length(max=1000)])
    head_doctor_id = SelectField('Head of Department', coerce=int, validators=[Optional()])
    is_active = BooleanField('Active', default=True)
    submit = SubmitField('Save Department')


class RoomForm(FlaskForm):
    """Create or edit a hospital room."""
    room_number = StringField('Room Number', validators=[DataRequired(), Length(max=20)])
    room_type = SelectField(
        'Room Type',
        choices=[(rt, rt.replace('_', ' ').title()) for rt in ROOM_TYPES],
        validators=[DataRequired()]
    )
    floor = IntegerField('Floor', validators=[Optional(), NumberRange(min=0, max=50)])
    capacity = IntegerField('Bed Capacity', validators=[DataRequired(), NumberRange(min=1, max=20)])
    daily_rate = FloatField('Daily Rate (₹)', validators=[Optional(), NumberRange(min=0)])
    description = TextAreaField('Description', validators=[Optional(), Length(max=500)])
    is_available = BooleanField('Available', default=True)
    submit = SubmitField('Save Room')


class MedicineForm(FlaskForm):
    """Add or edit a medicine in the pharmacy inventory."""
    name = StringField('Medicine Name', validators=[DataRequired(), Length(max=200)])
    generic_name = StringField('Generic Name', validators=[Optional(), Length(max=200)])
    manufacturer = StringField('Manufacturer', validators=[Optional(), Length(max=200)])
    category = StringField('Category', validators=[Optional(), Length(max=100)])
    unit = StringField('Unit (e.g. tablet, ml)', validators=[Optional(), Length(max=50)])
    unit_price = FloatField('Unit Price (₹)', validators=[DataRequired(), NumberRange(min=0)])
    stock_quantity = IntegerField('Stock Quantity', validators=[DataRequired(), NumberRange(min=0)])
    reorder_level = IntegerField('Reorder Level', validators=[Optional(), NumberRange(min=0)])
    expiry_date = DateField('Expiry Date', validators=[Optional()])
    description = TextAreaField('Description', validators=[Optional(), Length(max=1000)])
    submit = SubmitField('Save Medicine')


class SystemSettingsForm(FlaskForm):
    """Admin system settings form."""
    hospital_name = StringField('Hospital Name', validators=[DataRequired(), Length(max=200)])
    hospital_address = TextAreaField('Address', validators=[Optional(), Length(max=500)])
    hospital_phone = StringField('Phone', validators=[Optional(), PhoneNumber()])
    hospital_email = StringField('Email', validators=[Optional(), Email()])
    items_per_page = IntegerField(
        'Items Per Page',
        validators=[DataRequired(), NumberRange(min=5, max=100)]
    )
    maintenance_mode = BooleanField('Maintenance Mode')
    submit = SubmitField('Save Settings')
