"""
app/controllers/appointment_controller.py - Appointment Controller

Handles business logic for appointment-related operations,
acting as a bridge between routes and services.
"""

from flask import request, jsonify
from flask_login import current_user
from app.services.appointment_service import AppointmentService
from app.middlewares.auth_middleware import require_auth
from app.middlewares.error_middleware import ValidationError, NotFoundError


class AppointmentController:
    """Controller for appointment operations."""
    
    def __init__(self):
        self.appointment_service = AppointmentService()
    
    @require_auth
    def get_available_slots(self):
        """
        Get available appointment slots for a doctor.
        
        Returns:
            JSON response with available time slots
        """
        try:
            doctor_id = request.args.get('doctor_id', type=int)
            date = request.args.get('date')
            
            if not doctor_id or not date:
                raise ValidationError('doctor_id and date are required')
            
            slots = self.appointment_service.get_available_slots(doctor_id, date)
            
            return jsonify({
                'status': 'success',
                'data': slots
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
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
            
            appointment = self.appointment_service.book_appointment(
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
    def reschedule_appointment(self, appointment_id):
        """
        Reschedule an existing appointment.
        
        Args:
            appointment_id: ID of the appointment to reschedule
            
        Returns:
            JSON response with updated appointment
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            appointment = self.appointment_service.reschedule_appointment(
                current_user.id, appointment_id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Appointment rescheduled successfully',
                'data': appointment.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def cancel_appointment(self, appointment_id):
        """
        Cancel an appointment.
        
        Args:
            appointment_id: ID of the appointment to cancel
            
        Returns:
            JSON response with cancellation confirmation
        """
        try:
            self.appointment_service.cancel_appointment(
                current_user.id, appointment_id
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Appointment cancelled successfully'
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def get_appointment(self, appointment_id):
        """
        Get appointment details.
        
        Args:
            appointment_id: ID of the appointment
            
        Returns:
            JSON response with appointment details
        """
        try:
            appointment = self.appointment_service.get_appointment(
                current_user.id, appointment_id
            )
            
            if not appointment:
                raise NotFoundError('Appointment not found')
            
            return jsonify({
                'status': 'success',
                'data': appointment.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def get_appointments(self):
        """
        Get user's appointments with filtering.
        
        Returns:
            JSON response with appointments list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            date_from = request.args.get('date_from')
            date_to = request.args.get('date_to')
            
            appointments = self.appointment_service.get_appointments(
                current_user.id, page, per_page, status, date_from, date_to
            )
            
            return jsonify({
                'status': 'success',
                'data': appointments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    def update_appointment_status(self, appointment_id):
        """
        Update appointment status (for doctors/admins).
        
        Args:
            appointment_id: ID of the appointment
            
        Returns:
            JSON response with updated appointment
        """
        try:
            data = request.get_json()
            
            if not data or 'status' not in data:
                raise ValidationError('Status is required')
            
            appointment = self.appointment_service.update_status(
                current_user.id, appointment_id, data['status']
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Appointment status updated successfully',
                'data': appointment.to_dict()
            }), 200
            
        except Exception as e:
            raise


# Create controller instance
appointment_controller = AppointmentController()
