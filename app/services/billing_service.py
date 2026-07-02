"""
app/services/billing_service.py - Billing Service

NOTE: Full implementation in Phase 3.
"""


class BillingService:
    @staticmethod
    def create_invoice(patient_id: int, items: list) -> dict:
        """Generate a new invoice for a patient."""
        raise NotImplementedError("BillingService.create_invoice – Phase 3")

    @staticmethod
    def process_payment(bill_id: int, amount: float, method: str) -> dict:
        """Record a payment against an invoice."""
        raise NotImplementedError("BillingService.process_payment – Phase 3")

    @staticmethod
    def get_invoices_for_patient(patient_id: int) -> list:
        """Retrieve all invoices for a patient."""
        raise NotImplementedError("BillingService.get_invoices_for_patient – Phase 3")

    @staticmethod
    def get_revenue_summary(period: str = 'monthly') -> dict:
        """Aggregate revenue data for admin reports."""
        raise NotImplementedError("BillingService.get_revenue_summary – Phase 3")
