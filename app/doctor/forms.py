from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired

class DiagnosisForm(FlaskForm):
    """Diagnosis form"""
    diagnosis = TextAreaField('Diagnosis', validators=[DataRequired()])
    treatment = TextAreaField('Treatment Plan', validators=[DataRequired()])
    submit = SubmitField('Save Diagnosis')

class PrescriptionForm(FlaskForm):
    """Prescription form"""
    medications = TextAreaField('Medications', validators=[DataRequired()])
    submit = SubmitField('Save Prescription')