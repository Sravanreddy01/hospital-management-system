"""
app/routes/pharmacy.py - Pharmacy Route Blueprint

Handles medicine inventory, stock alerts, and dispensing management.
"""

from flask import Blueprint, render_template
from flask_login import login_required

pharmacy_bp = Blueprint('pharmacy', __name__)


@pharmacy_bp.route('/')
@login_required
def index():
    """Pharmacy inventory overview."""
    return render_template('admin/pharmacy.html', title='Pharmacy')


@pharmacy_bp.route('/medicines')
@login_required
def medicines():
    """Medicine inventory listing."""
    return render_template('admin/pharmacy.html', title='Medicines')


@pharmacy_bp.route('/medicines/<int:medicine_id>')
@login_required
def medicine_detail(medicine_id):
    """Single medicine detail and stock info."""
    return render_template('admin/pharmacy.html', title='Medicine Detail', medicine_id=medicine_id)


@pharmacy_bp.route('/dispense', methods=['GET', 'POST'])
@login_required
def dispense():
    """Dispense medicine from pharmacy."""
    return render_template('admin/pharmacy.html', title='Dispense Medicine')
