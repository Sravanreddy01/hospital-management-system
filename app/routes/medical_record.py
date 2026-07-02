"""
app/routes/medical_record.py - Medical Record Route Blueprint

Handles patient medical history, diagnosis records,
treatment notes, and discharge summaries.
"""

from flask import Blueprint, render_template
from flask_login import login_required

medical_record_bp = Blueprint('medical_record', __name__)


@medical_record_bp.route('/')
@login_required
def index():
    """Medical records listing."""
    return render_template('patient/medical_records.html', title='Medical Records')


@medical_record_bp.route('/<int:record_id>')
@login_required
def detail(record_id):
    """Single medical record detail."""
    return render_template('patient/medical_records.html', title='Medical Record', record_id=record_id)


@medical_record_bp.route('/new', methods=['GET', 'POST'])
@login_required
def create():
    """Create a new medical record (doctor access)."""
    return render_template('doctor/patient_detail.html', title='New Medical Record')
