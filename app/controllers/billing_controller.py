"""
app/controllers/billing_controller.py - Billing Controller

Handles business logic for billing-related operations,
acting as a bridge between routes and services.
"""

from flask import request, jsonify
from flask_login import current_user
from app.services.billing_service import BillingService
from app.middlewares.auth_middleware import require_auth
from app.middlewares.error_middleware import ValidationError, NotFoundError


class BillingController:
    """Controller for billing operations."""
    
    def __init__(self):
        self.billing_service = BillingService()
    
    @require_auth
    def create_bill(self):
        """
        Create a new bill.
        
        Returns:
            JSON response with created bill
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            bill = self.billing_service.create_bill(data)
            
            return jsonify({
                'status': 'success',
                'message': 'Bill created successfully',
                'data': bill.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    def get_bill(self, bill_id):
        """
        Get bill details.
        
        Args:
            bill_id: ID of the bill
            
        Returns:
            JSON response with bill details
        """
        try:
            bill = self.billing_service.get_bill(current_user.id, bill_id)
            
            if not bill:
                raise NotFoundError('Bill not found')
            
            return jsonify({
                'status': 'success',
                'data': bill.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def get_bills(self):
        """
        Get user's bills with filtering.
        
        Returns:
            JSON response with bills list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            
            bills = self.billing_service.get_bills(
                current_user.id, page, per_page, status
            )
            
            return jsonify({
                'status': 'success',
                'data': bills
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def process_payment(self, bill_id):
        """
        Process a payment for a bill.
        
        Args:
            bill_id: ID of the bill
            
        Returns:
            JSON response with payment details
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('Payment details required')
            
            payment = self.billing_service.process_payment(
                current_user.id, bill_id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Payment processed successfully',
                'data': payment.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    def get_payments(self, bill_id):
        """
        Get payments for a bill.
        
        Args:
            bill_id: ID of the bill
            
        Returns:
            JSON response with payments list
        """
        try:
            payments = self.billing_service.get_bill_payments(
                current_user.id, bill_id
            )
            
            return jsonify({
                'status': 'success',
                'data': payments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def get_revenue_report(self):
        """
        Get revenue report (for admins).
        
        Returns:
            JSON response with revenue data
        """
        try:
            period = request.args.get('period', 'month')
            department = request.args.get('department')
            
            report = self.billing_service.get_revenue_report(period, department)
            
            return jsonify({
                'status': 'success',
                'data': report
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def create_insurance_claim(self, bill_id):
        """
        Create an insurance claim for a bill.
        
        Args:
            bill_id: ID of the bill
            
        Returns:
            JSON response with claim details
        """
        try:
            data = request.get_json()
            
            claim = self.billing_service.create_insurance_claim(
                current_user.id, bill_id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Insurance claim created successfully',
                'data': claim.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    def get_insurance_claims(self):
        """
        Get insurance claims.
        
        Returns:
            JSON response with claims list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            
            claims = self.billing_service.get_insurance_claims(
                current_user.id, page, per_page, status
            )
            
            return jsonify({
                'status': 'success',
                'data': claims
            }), 200
            
        except Exception as e:
            raise


# Create controller instance
billing_controller = BillingController()
