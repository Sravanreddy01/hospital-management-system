"""
app/services/pharmacy_service.py - Pharmacy Service

NOTE: Full implementation in Phase 3.
"""

from datetime import date, datetime, timedelta
from app.extensions import db
from app.models import Prescription, Medicine


class PharmacyService:
    @staticmethod
    def dispense(prescription_id: int, quantity: int):
        """Dispense medicine for a prescription and update stock."""
        prescription = Prescription.query.get(prescription_id)
        if not prescription:
            raise ValueError('Prescription not found')

        medicine = Medicine.query.filter_by(is_active=True).order_by(Medicine.quantity_in_stock.desc()).first()
        if not medicine:
            raise ValueError('No medicine inventory found')
        if medicine.quantity_in_stock < quantity:
            raise ValueError('Insufficient stock')

        medicine.quantity_in_stock -= quantity
        prescription.status = 'dispensed'
        prescription.dispensed_at = datetime.utcnow()
        db.session.commit()
        return {
            'prescription_id': prescription.id,
            'medicine_id': medicine.id,
            'dispensed_quantity': quantity,
            'remaining_stock': medicine.quantity_in_stock
        }

    @staticmethod
    def get_low_stock_alerts() -> list:
        """Return medicines below their reorder level."""
        items = Medicine.query.filter(Medicine.quantity_in_stock <= Medicine.reorder_level).all()
        return [item.to_dict() for item in items]

    @staticmethod
    def get_expiry_alerts(days_ahead: int = 30) -> list:
        """Return medicines expiring within the given number of days."""
        threshold = date.today() + timedelta(days=days_ahead)
        items = Medicine.query.filter(
            Medicine.expiry_date.isnot(None),
            Medicine.expiry_date <= threshold
        ).all()
        return [item.to_dict() for item in items]
