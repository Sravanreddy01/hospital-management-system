"""
app/controllers/patient_controller.py - Patient Controller

Handles business logic for patient-related operations,
acting as a bridge between routes and services.
"""

from flask import request, jsonify
from flask_login import current_user
from app.services.patient_service import PatientService
from app.middlewares.auth_middleware import require_auth, require_patient
from app.middlewares.error_middleware import ValidationError, NotFoundError


class PatientController:
    """Controller for patient operations."""
    
    def __init__(self):
        self.patient_service = PatientService()
    
    @require_auth
    @require_patient
    def get_profile(self):
        """
        Get current patient's profile.
        
        Returns:
            JSON response with patient profile data
        """
        try:
            patient = self.patient_service.get_patient_by_user_id(current_user.id)
            if not patient:
                raise NotFoundError('Patient profile not found')
            
            return jsonify({
                'status': 'success',
                'data': patient.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def update_profile(self):
        """
        Update current patient's profile.
        
        Returns:
            JSON response with updated profile data
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            patient = self.patient_service.update_patient_profile(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Profile updated successfully',
                'data': patient.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def get_appointments(self):
        """
        Get current patient's appointments.
        
        Returns:
            JSON response with appointments list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            
            appointments = self.patient_service.get_patient_appointments(
                current_user.id, page, per_page, status
            )
            
            return jsonify({
                'status': 'success',
                'data': appointments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def book_appointment(self):
        """
        Book a new appointment.
        
        Returns:
            JSON response with appointment details
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            appointment = self.patient_service.book_appointment(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Appointment booked successfully',
                'data': appointment.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def cancel_appointment(self, appointment_id):
        """
        Cancel an appointment.
        
        Args:
            appointment_id: ID of the appointment to cancel
            
        Returns:
            JSON response with cancellation confirmation
        """
        try:
            self.patient_service.cancel_appointment(
                current_user.id, appointment_id
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Appointment cancelled successfully'
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def get_medical_records(self):
        """
        Get current patient's medical records.
        
        Returns:
            JSON response with medical records
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            
            records = self.patient_service.get_medical_records(
                current_user.id, page, per_page
            )
            
            return jsonify({
                'status': 'success',
                'data': records
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def get_prescriptions(self):
        """
        Get current patient's prescriptions.
        
        Returns:
            JSON response with prescriptions
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            
            prescriptions = self.patient_service.get_prescriptions(
                current_user.id, page, per_page
            )
            
            return jsonify({
                'status': 'success',
                'data': prescriptions
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def get_bills(self):
        """
        Get current patient's bills.
        
        Returns:
            JSON response with bills
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            
            bills = self.patient_service.get_bills(
                current_user.id, page, per_page, status
            )
            
            return jsonify({
                'status': 'success',
                'data': bills
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def submit_feedback(self):
        """
        Submit feedback.
        
        Returns:
            JSON response with feedback confirmation
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            feedback = self.patient_service.submit_feedback(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Feedback submitted successfully',
                'data': feedback.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def get_notifications(self):
        """
        Get current patient's notifications.
        
        Returns:
            JSON response with notifications
        """
        try:
            unread_only = request.args.get('unread_only', False, type=bool)
            
            notifications = self.patient_service.get_notifications(
                current_user.id, unread_only
            )
            
            return jsonify({
                'status': 'success',
                'data': notifications
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_patient
    def mark_notification_read(self, notification_id):
        """
        Mark a notification as read.
        
        Args:
            notification_id: ID of the notification to mark as read
            
        Returns:
            JSON response with confirmation
        """
        try:
            self.patient_service.mark_notification_read(
                current_user.id, notification_id
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Notification marked as read'
            }), 200
            
        except Exception as e:
            raise


# Create controller instance
patient_controller = PatientController()
