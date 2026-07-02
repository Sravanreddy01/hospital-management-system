"""
app/routes/lab.py - Laboratory Route Blueprint

Handles lab test requests, sample tracking, and report distribution.
"""

from flask import Blueprint, render_template
from flask_login import login_required

lab_bp = Blueprint('lab', __name__)


@lab_bp.route('/')
@login_required
def index():
    """Lab tests and reports overview."""
    return render_template('patient/lab_reports.html', title='Laboratory')


@lab_bp.route('/requests')
@login_required
def requests():
    """Lab test requests management."""
    return render_template('admin/laboratory.html', title='Lab Requests')


@lab_bp.route('/reports')
@login_required
def reports():
    """Lab reports listing."""
    return render_template('patient/lab_reports.html', title='Lab Reports')


@lab_bp.route('/reports/<int:report_id>')
@login_required
def report_detail(report_id):
    """Single lab report detail."""
    return render_template('patient/lab_reports.html', title='Lab Report', report_id=report_id)
