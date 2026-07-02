"""
app/routes/billing.py - Billing Route Blueprint

Handles invoice generation, payment processing, and billing reports.
"""

from flask import Blueprint, render_template
from flask_login import login_required

billing_bp = Blueprint('billing', __name__)


@billing_bp.route('/')
@login_required
def index():
    """Billing overview / invoice list."""
    return render_template('patient/billing.html', title='Billing')


@billing_bp.route('/<int:bill_id>')
@login_required
def detail(bill_id):
    """Single invoice detail and payment options."""
    return render_template('patient/billing.html', title='Invoice Detail', bill_id=bill_id)


@billing_bp.route('/<int:bill_id>/pay', methods=['GET', 'POST'])
@login_required
def pay(bill_id):
    """Payment page for an invoice."""
    return render_template('patient/billing.html', title='Make Payment', bill_id=bill_id)
