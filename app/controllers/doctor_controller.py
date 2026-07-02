"""
app/controllers/doctor_controller.py - Doctor Controller

Handles business logic for doctor-related operations,
acting as a bridge between routes and services.
"""

from flask import request, jsonify
from flask_login import current_user
from app.services.doctor_service import DoctorService
from app.middlewares.auth_middleware import require_auth, require_doctor
from app.middlewares.error_middleware import ValidationError, NotFoundError


class DoctorController:
    """Controller for doctor operations."""
    
    def __init__(self):
        self.doctor_service = DoctorService()
    
    @require_auth
    @require_doctor
    def get_profile(self):
        """
        Get current doctor's profile.
        
        Returns:
            JSON response with doctor profile data
        """
        try:
            doctor = self.doctor_service.get_doctor_by_user_id(current_user.id)
            if not doctor:
                raise NotFoundError('Doctor profile not found')
            
            return jsonify({
                'status': 'success',
                'data': doctor.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def update_profile(self):
        """
        Update current doctor's profile.
        
        Returns:
            JSON response with updated profile data
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            doctor = self.doctor_service.update_doctor_profile(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Profile updated successfully',
                'data': doctor.to_dict()
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def get_today_appointments(self):
        """
        Get today's appointments for the doctor.
        
        Returns:
            JSON response with today's appointments
        """
        try:
            appointments = self.doctor_service.get_today_appointments(
                current_user.id
            )
            
            return jsonify({
                'status': 'success',
                'data': appointments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def get_appointments(self):
        """
        Get doctor's appointments with filtering.
        
        Returns:
            JSON response with appointments list
        """
        try:
            page = request.args.get('page', 1, type=int)
            per_page = request.args.get('per_page', 10, type=int)
            status = request.args.get('status')
            date_from = request.args.get('date_from')
            date_to = request.args.get('date_to')
            
            appointments = self.doctor_service.get_appointments(
                current_user.id, page, per_page, status, date_from, date_to
            )
            
            return jsonify({
                'status': 'success',
                'data': appointments
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def get_patient_records(self, patient_id):
        """
        Get patient's medical records.
        
        Args:
            patient_id: ID of the patient
            
        Returns:
            JSON response with patient records
        """
        try:
            records = self.doctor_service.get_patient_medical_records(
                patient_id
            )
            
            return jsonify({
                'status': 'success',
                'data': records
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def create_medical_record(self):
        """
        Create a new medical record.
        
        Returns:
            JSON response with created record
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            record = self.doctor_service.create_medical_record(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Medical record created successfully',
                'data': record.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def create_prescription(self):
        """
        Create a new prescription.
        
        Returns:
            JSON response with created prescription
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            prescription = self.doctor_service.create_prescription(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Prescription created successfully',
                'data': prescription.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def request_lab_test(self):
        """
        Request a laboratory test.
        
        Returns:
            JSON response with lab request details
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            lab_request = self.doctor_service.request_lab_test(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Lab test requested successfully',
                'data': lab_request.to_dict()
            }), 201
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def update_availability(self):
        """
        Update doctor's availability.
        
        Returns:
            JSON response with updated availability
        """
        try:
            data = request.get_json()
            
            if not data:
                raise ValidationError('No data provided')
            
            availability = self.doctor_service.update_availability(
                current_user.id, data
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Availability updated successfully',
                'data': availability
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def get_schedule(self):
        """
        Get doctor's schedule.
        
        Returns:
            JSON response with schedule
        """
        try:
            date_from = request.args.get('date_from')
            date_to = request.args.get('date_to')
            
            schedule = self.doctor_service.get_schedule(
                current_user.id, date_from, date_to
            )
            
            return jsonify({
                'status': 'success',
                'data': schedule
            }), 200
            
        except Exception as e:
            raise
    
    @require_auth
    @require_doctor
    def get_revenue_summary(self):
        """
        Get doctor's revenue summary.
        
        Returns:
            JSON response with revenue data
        """
        try:
            period = request.args.get('period', 'month')
            
            revenue = self.doctor_service.get_revenue_summary(
                current_user.id, period
            )
            
            return jsonify({
                'status': 'success',
                'data': revenue
            }), 200
            
        except Exception as e:
            raise


# Create controller instance
doctor_controller = DoctorController()
