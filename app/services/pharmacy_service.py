"""
app/services/pharmacy_service.py - Pharmacy Service

NOTE: Full implementation in Phase 3.
"""


class PharmacyService:
    @staticmethod
    def dispense(prescription_id: int, quantity: int):
        """Dispense medicine for a prescription and update stock."""
        raise NotImplementedError("PharmacyService.dispense – Phase 3")

    @staticmethod
    def get_low_stock_alerts() -> list:
        """Return medicines below their reorder level."""
        raise NotImplementedError("PharmacyService.get_low_stock_alerts – Phase 3")

    @staticmethod
    def get_expiry_alerts(days_ahead: int = 30) -> list:
        """Return medicines expiring within the given number of days."""
        raise NotImplementedError("PharmacyService.get_expiry_alerts – Phase 3")
