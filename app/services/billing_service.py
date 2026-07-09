"""
app/services/billing_service.py - Billing Service

NOTE: Full implementation in Phase 3.
"""

from datetime import datetime
from decimal import Decimal
from sqlalchemy import func
from app.extensions import db
from app.models import Bill, Payment


class BillingService:
    @staticmethod
    def create_invoice(patient_id: int, items: list) -> dict:
        """Generate a new invoice for a patient."""
        total = sum(Decimal(str(item.get('amount', 0))) for item in items)
        discount = Decimal('0.00')
        tax = total * Decimal('0.00')
        net = total - discount + tax
        bill_number = f"BILL-{patient_id}-{int(datetime.utcnow().timestamp())}"
        descriptions = [item.get('description', 'Service') for item in items]

        bill = Bill(
            bill_number=bill_number,
            total_amount=total,
            discount_amount=discount,
            tax_amount=tax,
            net_amount=net,
            description='; '.join(descriptions),
            patient_id=patient_id,
            status='pending'
        )
        db.session.add(bill)
        db.session.commit()
        return bill.to_dict()

    @staticmethod
    def process_payment(bill_id: int, amount: float, method: str) -> dict:
        """Record a payment against an invoice."""
        bill = Bill.query.get(bill_id)
        if not bill:
            raise ValueError('Bill not found')

        payment = Payment(
            payment_number=f"PAY-{bill_id}-{int(datetime.utcnow().timestamp())}",
            amount=Decimal(str(amount)),
            payment_method=method,
            patient_id=bill.patient_id,
            bill_id=bill.id,
            status='completed'
        )
        db.session.add(payment)

        balance_due = Decimal(str(bill.get_balance_due())) - Decimal(str(amount))
        if balance_due <= Decimal('0'):
            bill.status = 'paid'
            bill.paid_at = datetime.utcnow()
        else:
            bill.status = 'partially_paid'
        db.session.commit()
        return payment.to_dict()

    @staticmethod
    def get_invoices_for_patient(patient_id: int) -> list:
        """Retrieve all invoices for a patient."""
        invoices = Bill.query.filter_by(patient_id=patient_id).order_by(Bill.created_at.desc()).all()
        return [item.to_dict() for item in invoices]

    @staticmethod
    def get_revenue_summary(period: str = 'monthly') -> dict:
        """Aggregate revenue data for admin reports."""
        paid_query = Payment.query.filter_by(status='completed')
        total_revenue = paid_query.with_entities(func.coalesce(func.sum(Payment.amount), 0)).scalar()
        payment_count = paid_query.count()
        return {
            'period': period,
            'total_revenue': float(total_revenue or 0),
            'payments_count': payment_count
        }
